import contextlib
import io
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import ysdadev  # noqa: E402


class YsdadevRegistryTests(unittest.TestCase):
    def test_list_default_shows_supported_and_all_shows_everything(self):
        # 기본 list: supported & visible 만 노출
        default_out = io.StringIO()
        with contextlib.redirect_stdout(default_out):
            self.assertEqual(ysdadev.cmd_list([]), 0)
        default_text = default_out.getvalue()
        for entry in ysdadev.COMMANDS.values():
            if entry.status == "supported" and entry.visible:
                self.assertIn(entry.name, default_text)
        # unsupported 는 기본 list 에서 숨고 --all 에서 드러난다
        self.assertNotIn("build", default_text)

        all_out = io.StringIO()
        with contextlib.redirect_stdout(all_out):
            self.assertEqual(ysdadev.cmd_list(["--all"]), 0)
        all_text = all_out.getvalue()
        for entry in ysdadev.COMMANDS.values():
            if entry.visible:
                self.assertIn(entry.name, all_text)

    def test_list_json_uses_registry(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            exit_code = ysdadev.cmd_list(["--json"])

        self.assertEqual(exit_code, 0)
        payload = json.loads(output.getvalue())
        # --json 은 capability 전체 registry 를 기계가독 형태로 노출한다
        listed = {item["canonical_name"] for item in payload["commands"]}
        expected = set(ysdadev.COMMANDS)
        self.assertEqual(listed, expected)
        for item in payload["commands"]:
            self.assertIn("status", item)

    def test_new_visible_registry_command_is_listed_automatically(self):
        def noop(_args):
            return 0

        original = dict(ysdadev.COMMANDS)
        try:
            ysdadev.COMMANDS["sample auto"] = ysdadev.CommandEntry(
                name="sample auto",
                summary="Sample command for registry reflection test",
                requires_owner_execution=False,
                handler=noop,
            )
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                ysdadev.cmd_list([])
            self.assertIn("sample auto", output.getvalue())
        finally:
            ysdadev.COMMANDS.clear()
            ysdadev.COMMANDS.update(original)

    def test_devtool_json_does_not_drift_from_registry(self):
        self.assertEqual(ysdadev.check_devtool_registry_drift(), 0)

    def test_devtool_md_documented_commands_exist_in_registry(self):
        text = (ROOT / ".ysda-harness" / "devtool.md").read_text(encoding="utf-8")
        documented = set()
        for line in text.splitlines():
            if not line.startswith("| `"):
                continue
            command = line.split("`", 2)[1]
            documented.add(command.replace(" <bundle>", ""))

        visible = {entry.name for entry in ysdadev.COMMANDS.values() if entry.visible}
        self.assertTrue(documented)
        self.assertTrue(documented.issubset(visible))

    def test_release_consistency_passes_on_self(self):
        import os as _os

        cwd = Path.cwd()
        try:
            _os.chdir(ROOT)
            self.assertEqual(ysdadev.check_release_consistency(), 0)
        finally:
            _os.chdir(cwd)

    def test_unknown_command_fails_without_fallback(self):
        entry, _args = ysdadev.resolve_command(["not-a-real-command"])
        self.assertIsNone(entry)


class YsdadevDiagnosticsTests(unittest.TestCase):
    def test_diagnose_creates_bundle_with_required_files(self):
        original_run_root = ysdadev.RUN_ROOT
        tmp = Path(tempfile.mkdtemp())
        try:
            ysdadev.RUN_ROOT = tmp / "diagnostics"
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                exit_code = ysdadev.cmd_diagnose([])

            self.assertEqual(exit_code, 0)
            bundles = list(ysdadev.RUN_ROOT.iterdir())
            self.assertEqual(len(bundles), 1)
            bundle = bundles[0]
            self.assertTrue((bundle / "manifest.json").exists())
            self.assertTrue((bundle / "diagnostic-summary.md").exists())
            self.assertTrue((bundle / "fix-request-prompt.md").exists())
        finally:
            ysdadev.RUN_ROOT = original_run_root
            shutil.rmtree(tmp, ignore_errors=True)

    def test_redaction_removes_common_credentials(self):
        raw = (
            "Authorization: Bearer abc123\n"
            "password=supersecret\n"
            "api_key=plainapikey\n"
            "C:\\Users\\Youngsoo\\private\\file.txt\n"
        )
        redacted = ysdadev.redact_text(raw)

        self.assertNotIn("abc123", redacted)
        self.assertNotIn("supersecret", redacted)
        self.assertNotIn("plainapikey", redacted)
        self.assertNotIn("Youngsoo", redacted)
        self.assertIn("[REDACTED]", redacted)


if __name__ == "__main__":
    unittest.main()
