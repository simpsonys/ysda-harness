#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YSDA Harness DevTool Façade implementation v2.8.8.
Supports local repository compliance checks, registry-backed command listing,
and prompt-ready diagnostic bundles.
"""

from __future__ import annotations

import contextlib
import datetime as _dt
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from typing import Callable


TARGET_VERSION = "2.8.8"
ROOT = Path.cwd()
RUN_ROOT = Path(".ysda-harness") / "run" / "diagnostics"


@dataclass(frozen=True)
class CommandEntry:
    name: str
    summary: str
    requires_owner_execution: bool
    handler: Callable[[list[str]], int]
    platform_constraints: str = "all"
    profile_constraints: str = "default"
    visible: bool = True
    aliases: tuple[str, ...] = field(default_factory=tuple)
    mapping: str = "scripts/ysdadev.py"


def load_json(path: Path) -> dict | None:
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_version_info() -> dict | None:
    return load_json(Path(".ysda-harness") / "harness-version.json")


def load_devtool_json() -> dict | None:
    return load_json(Path(".ysda-harness") / "devtool.json")


def redact_text(text: str) -> str:
    replacements = [
        (r"(?i)(authorization\s*[:=]\s*bearer\s+)[^\s]+", r"\1[REDACTED]"),
        (r"(?i)(authorization\s*[:=]\s*)[^\r\n]+", r"\1[REDACTED]"),
        (r"(?i)(api[_-]?key\s*[:=]\s*)[^\s,;]+", r"\1[REDACTED]"),
        (r"(?i)(token\s*[:=]\s*)[^\s,;]+", r"\1[REDACTED]"),
        (r"(?i)(password\s*[:=]\s*)[^\s,;]+", r"\1[REDACTED]"),
        (r"(?i)(secret\s*[:=]\s*)[^\s,;]+", r"\1[REDACTED]"),
        (r"(?i)(cookie\s*[:=]\s*)[^\r\n]+", r"\1[REDACTED]"),
        (r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----", "[REDACTED_PRIVATE_KEY]"),
        (r"(?i)([A-Z]:\\Users\\)[^\\\r\n]+", r"\1[USER]"),
        (r"(?i)(/Users/)[^/\r\n]+", r"\1[USER]"),
        (r"(?i)(/home/)[^/\r\n]+", r"\1[USER]"),
    ]
    redacted = text
    for pattern, replacement in replacements:
        redacted = re.sub(pattern, replacement, redacted, flags=re.DOTALL)
    return redacted


def tail_text(text: str, max_chars: int = 8000) -> str:
    if len(text) <= max_chars:
        return text
    return text[-max_chars:]


def command_payload(entry: CommandEntry) -> dict:
    return {
        "name": entry.name,
        "summary": entry.summary,
        "requires_owner_execution": entry.requires_owner_execution,
        "gating": "owner-gated" if entry.requires_owner_execution else "agent-safe",
        "mapping": entry.mapping,
        "platform_constraints": entry.platform_constraints,
        "profile_constraints": entry.profile_constraints,
        "visible": entry.visible,
        "aliases": list(entry.aliases),
    }


def cmd_info(args: list[str] | None = None) -> int:
    info = load_version_info()
    if not info:
        print("Error: .ysda-harness/harness-version.json 파일을 찾을 수 없거나 올바르지 않습니다.")
        return 1

    print("=========================================")
    print("YSDA Harness DevTool Façade v" + info.get("harness_version", "unknown"))
    print("=========================================")
    print(f"적용 모드 (Applied Mode): {info.get('applied_mode', 'unknown')}")
    print(f"도입 깊이 (Adoption Depth): {info.get('adoption_depth', 'null')}")
    print(f"적용 날짜 (Applied Date): {info.get('applied_date', 'unknown')}")
    print(f"표준 저장소 (Canonical): {info.get('canonical_root', 'unknown')}")
    print(f"AGENTS 미러 버전: {info.get('agents_md_mirror_version', 'unknown')}")
    print("설명:")
    for note in info.get("notes", []):
        print(f" - {note}")
    print("=========================================")
    return 0


def cmd_list(args: list[str] | None = None) -> int:
    args = args or []
    visible_commands = [command_payload(entry) for entry in COMMANDS.values() if entry.visible]
    if "--json" in args:
        print(json.dumps({"commands": visible_commands}, ensure_ascii=False, indent=2))
        return 0

    print("=========================================")
    print("YSDA Harness Configured Façade Commands")
    print("=========================================")
    for entry in COMMANDS.values():
        if not entry.visible:
            continue
        gated = "Gated (Owner Only)" if entry.requires_owner_execution else "Agent-Safe"
        alias_text = f" aliases: {', '.join(entry.aliases)}" if entry.aliases else ""
        print(f"  {entry.name:<14} : {entry.summary} ({gated}){alias_text}")
    print("=========================================")
    return 0


def cmd_doctor(args: list[str] | None = None) -> int:
    print("=========================================")
    print("YSDA Environment Diagnostics (doctor)")
    print("=========================================")

    errors = 0
    py_ver = sys.version_info
    py_ver_str = f"{py_ver.major}.{py_ver.minor}.{py_ver.micro}"
    if py_ver.major == 3 and py_ver.minor >= 8:
        print(f"[ PASS ] Python Version: {py_ver_str} (>= 3.8)")
    else:
        print(f"[ FAIL ] Python Version: {py_ver_str} (Python 3.8+ 이상이 필요합니다.)")
        errors += 1

    try:
        git_ver = subprocess.check_output(["git", "--version"], stderr=subprocess.STDOUT).decode("utf-8").strip()
        print(f"[ PASS ] Git Command: {git_ver}")
    except Exception:
        print("[ FAIL ] Git Command: 'git' 명령어를 실행할 수 없습니다. Git 설치 및 PATH를 확인하세요.")
        errors += 1

    print("=========================================")
    return 1 if errors else 0


def cmd_check(args: list[str] | None = None) -> int:
    print("=========================================")
    print("YSDA Repository Compliance Checker (check)")
    print("=========================================")

    required_files = [
        "AGENTS.md",
        "README.md",
        os.path.join("workflow", "STATUS.md"),
        os.path.join("workflow", "ROLES.md"),
        os.path.join("workflow", "IO-CONTRACT.md"),
        os.path.join("workflow", "artifact-registry.md"),
        os.path.join("workflow", "traceability-matrix.md"),
        os.path.join("quality", "quality-bar.md"),
        os.path.join("reports", "progress.md"),
        os.path.join("reports", "qna-log.md"),
        os.path.join(".ysda-harness", "harness-version.json"),
        os.path.join(".ysda-harness", "invocation-prompts.md"),
        os.path.join(".ysda-harness", "devtool.json"),
        os.path.join(".ysda-harness", "devtool.md"),
        os.path.join("standards", "ysda-harness-common.md"),
        os.path.join("standards", "ysda-project-init-harness-standard.md"),
        os.path.join("standards", "ysda-existing-project-harness-adoption-standard.md"),
    ]

    warnings = 0
    errors = 0

    print("1. 필수 하네스 구성 파일 점검:")
    for filepath in required_files:
        if os.path.exists(filepath):
            print(f"  [ PASS ] {filepath}")
        else:
            print(f"  [ ERROR ] 필수 파일 누락: {filepath}")
            errors += 1

    print("\n2. 메타데이터 설정 파일 점검:")
    info = load_version_info()
    if info:
        print("  [ PASS ] .ysda-harness/harness-version.json 파싱 완료")
        if info.get("harness_version") == TARGET_VERSION:
            print(f"  [ PASS ] Harness 버전: {info.get('harness_version')}")
        else:
            print(f"  [ WARN ] Harness 버전 정보 불일치: {info.get('harness_version')} (v{TARGET_VERSION} 권장)")
            warnings += 1

        if "adoption_depth" in info:
            print(f"  [ PASS ] adoption_depth 필드 존재: {info.get('adoption_depth')}")
        else:
            print("  [ ERROR ] adoption_depth 필드가 누락되었습니다. (v2.8.7+ 핵심)")
            errors += 1

        if "agents_md_mirror_version" in info:
            print(f"  [ PASS ] agents_md_mirror_version 필드 존재: {info.get('agents_md_mirror_version')}")
        else:
            print("  [ ERROR ] agents_md_mirror_version 필드가 누락되었습니다. (v2.8.7+ 핵심)")
            errors += 1

        if info.get("applied_mode") == "self-hosted":
            print(f"  [ PASS ] 적용 모드: {info.get('applied_mode')}")
        else:
            print(f"  [ ERROR ] 적용 모드 오류: {info.get('applied_mode')} ('self-hosted'여야 합니다.)")
            errors += 1
    else:
        print("  [ ERROR ] .ysda-harness/harness-version.json 파일이 존재하지 않거나 JSON 형식이 아닙니다.")
        errors += 1

    print("\n3. AGENTS.md 미러 마커 점검:")
    agents_path = Path("AGENTS.md")
    if agents_path.exists():
        content = agents_path.read_text(encoding="utf-8")
        marker_match = re.search(r"<!-- ysda-runtime-mirror: Common v([\d.]+) \(C31/C9/C20/C19\) -->", content)
        if marker_match:
            mirror_ver = marker_match.group(1)
            print(f"  [ PASS ] 미러 마커 발견: v{mirror_ver}")
            if info and mirror_ver != info.get("agents_md_mirror_version"):
                print(f"  [ ERROR ] 메타데이터와 미러 버전 불일치: 메타{info.get('agents_md_mirror_version')} vs 미러{mirror_ver}")
                errors += 1
        else:
            print("  [ ERROR ] AGENTS.md 상단에 필수 미러 마커가 누락되었습니다.")
            errors += 1
    else:
        print("  [ ERROR ] AGENTS.md 파일이 없습니다.")
        errors += 1

    print("\n4. 과거 버전 템플릿/Clutter 찌꺼기 존재 여부 점검:")
    clutter_paths = [
        "templates",
        os.path.join("prompts", "ysda_notify_capture_harness_v2_8_apply_prompt.md"),
        "docs",
    ]
    for path in clutter_paths:
        if os.path.exists(path):
            if path == "docs":
                print("  [ ERROR ] v2.8.7+ 규정 위반: 'docs' 폴더가 존재합니다. 'doc'으로 이름 변경이 필요합니다.")
            else:
                print(f"  [ ERROR ] 오래된 템플릿/Clutter 잔존: '{path}' (반드시 삭제해야 합니다.)")
            errors += 1
        else:
            print(f"  [ PASS ] 오래된 잔여 파일 없음: '{path}'")

    print("\n5. DevTool registry drift 점검:")
    drift_errors = check_devtool_registry_drift(print_errors=True)
    errors += drift_errors

    print("\n=========================================")
    print(f"점검 결과 - 에러: {errors}건, 경고: {warnings}건")
    if errors > 0:
        print("[ RESULT ] 저장소가 하네스 표준에 어긋나 있습니다. 에러 항목을 해결하세요.")
        print("=========================================")
        return 1
    print(f"[ RESULT ] 저장소가 YSDA Harness v{TARGET_VERSION} 표준을 충족합니다! (PASS)")
    print("=========================================")
    return 0


def check_devtool_registry_drift(print_errors: bool = False) -> int:
    devtool = load_devtool_json()
    if not devtool:
        if print_errors:
            print("  [ ERROR ] .ysda-harness/devtool.json 파싱 실패")
        return 1

    errors = 0
    configured = devtool.get("commands", {})
    registry_visible = {entry.name: entry for entry in COMMANDS.values() if entry.visible}

    for name, entry in registry_visible.items():
        if name not in configured:
            if print_errors:
                print(f"  [ ERROR ] registry command 누락 in devtool.json: {name}")
            errors += 1
            continue
        data = configured[name]
        if data.get("description") != entry.summary:
            if print_errors:
                print(f"  [ ERROR ] description drift: {name}")
            errors += 1
        if bool(data.get("requires_owner_execution")) != entry.requires_owner_execution:
            if print_errors:
                print(f"  [ ERROR ] gating drift: {name}")
            errors += 1

    for name in configured:
        if name not in registry_visible:
            if print_errors:
                print(f"  [ ERROR ] devtool.json command 누락 in registry: {name}")
            errors += 1

    if devtool.get("devtool_version") != TARGET_VERSION:
        if print_errors:
            print(f"  [ ERROR ] devtool_version 불일치: {devtool.get('devtool_version')} vs {TARGET_VERSION}")
        errors += 1

    if print_errors and errors == 0:
        print("  [ PASS ] devtool.json과 execution registry 동기화")
    return errors


def capture_handler(name: str, args: list[str], output_dir: Path) -> dict:
    entry = COMMANDS[name]
    stdout = io.StringIO()
    exit_code = 0
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stdout):
        try:
            exit_code = entry.handler(args)
        except SystemExit as exc:
            exit_code = int(exc.code or 0)
        except Exception as exc:
            print(f"Unhandled diagnostic error: {exc}")
            exit_code = 1

    safe_name = name.replace(" ", "-")
    output_path = output_dir / f"{safe_name}.txt"
    output_path.write_text(stdout.getvalue(), encoding="utf-8")
    return {
        "command": name,
        "exit_code": exit_code,
        "output": str(output_path).replace("\\", "/"),
    }


def capture_subprocess(label: str, command: list[str], output_dir: Path) -> dict:
    output_path = output_dir / f"{label}.txt"
    try:
        proc = subprocess.run(command, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=20)
        output_path.write_text(proc.stdout, encoding="utf-8")
        return {
            "command": " ".join(command),
            "exit_code": proc.returncode,
            "output": str(output_path).replace("\\", "/"),
        }
    except Exception as exc:
        output_path.write_text(str(exc), encoding="utf-8")
        return {
            "command": " ".join(command),
            "exit_code": 1,
            "output": str(output_path).replace("\\", "/"),
        }


def create_bundle_dir() -> Path:
    timestamp = _dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    bundle = RUN_ROOT / timestamp
    suffix = 1
    while bundle.exists():
        bundle = RUN_ROOT / f"{timestamp}-{suffix}"
        suffix += 1
    (bundle / "command-output").mkdir(parents=True, exist_ok=True)
    (bundle / "logs").mkdir(parents=True, exist_ok=True)
    return bundle


def collect_configured_logs(bundle: Path) -> list[dict]:
    devtool = load_devtool_json() or {}
    sources = devtool.get("diagnostics", {}).get("log_sources", [])
    collected: list[dict] = []
    logs_dir = bundle / "logs"
    for source in sources:
        rel_path = source.get("path") if isinstance(source, dict) else None
        if not rel_path:
            continue
        path = Path(rel_path)
        if path.is_absolute() or ".." in path.parts:
            collected.append({"source": rel_path, "status": "skipped", "reason": "non_repo_local_path"})
            continue
        if not path.exists() or not path.is_file():
            collected.append({"source": rel_path, "status": "missing"})
            continue
        target = logs_dir / path.name
        shutil.copyfile(path, target)
        collected.append({"source": rel_path, "status": "copied", "output": str(target).replace("\\", "/")})
    return collected


def render_bundle_markdown(bundle: Path, manifest: dict) -> None:
    snippets: list[str] = []
    for folder in (bundle / "command-output", bundle / "logs"):
        for path in sorted(folder.glob("*")):
            if path.is_file():
                text = redact_text(tail_text(path.read_text(encoding="utf-8", errors="replace"), 2000))
                snippets.append(f"### {path.name}\n\n```text\n{text.strip()}\n```")

    info = load_version_info() or {}
    status = manifest.get("status", "UNKNOWN")
    failed = [item for item in manifest.get("commands", []) if item.get("exit_code", 0) != 0]
    failure_text = "none" if not failed else ", ".join(f"{item['command']}={item['exit_code']}" for item in failed)
    snippet_text = "\n\n".join(snippets) if snippets else "No configured logs or command output were available."

    summary = f"""# Diagnostic Summary

- Status: {status}
- Harness version: {info.get('harness_version', 'unknown')}
- Applied mode: {info.get('applied_mode', 'unknown')}
- Failed diagnostic steps: {failure_text}
- Bundle: {bundle.as_posix()}

## Redacted Key Excerpts

{snippet_text}
"""
    (bundle / "diagnostic-summary.md").write_text(summary, encoding="utf-8")

    prompt = f"""# Fix Request Prompt

## Problem Statement
Investigate the issue represented by this YSDA Harness diagnostic bundle.

## Reproduction Command
Run the failing project command or rerun `./ysdadev diagnose` / `.\\ysdadev.cmd diagnose` from the repository root.

## Expected vs Actual
- Expected: declared `ysdadev` commands and harness checks complete successfully.
- Actual: diagnostic status is {status}; failed steps: {failure_text}.

## Key Redacted Log Excerpts

{snippet_text}

## Environment Summary
- Harness version: {info.get('harness_version', 'unknown')}
- Applied mode: {info.get('applied_mode', 'unknown')}
- AGENTS mirror version: {info.get('agents_md_mirror_version', 'unknown')}

## Likely Relevant Files
- AGENTS.md
- .ysda-harness/devtool.json
- .ysda-harness/devtool.md
- scripts/ysdadev.py
- workflow/STATUS.md

## Constraints
- No push.
- No real-data apply.
- Owner-gated commands require explicit approval.
- Raw logs are transient and must not be committed.
"""
    (bundle / "fix-request-prompt.md").write_text(prompt, encoding="utf-8")


def cmd_diagnose(args: list[str] | None = None) -> int:
    bundle = create_bundle_dir()
    output_dir = bundle / "command-output"
    started = _dt.datetime.now().isoformat(timespec="seconds")
    commands = [
        capture_handler("info", [], output_dir),
        capture_handler("doctor", [], output_dir),
        capture_handler("list", ["--json"], output_dir),
        capture_subprocess("python-version", [sys.executable, "--version"], output_dir),
        capture_subprocess("git-version", ["git", "--version"], output_dir),
        capture_subprocess("git-status-short", ["git", "status", "--short"], output_dir),
    ]
    logs = collect_configured_logs(bundle)
    status = "PASS" if all(item["exit_code"] == 0 for item in commands) else "PARTIAL"
    manifest = {
        "schema_version": "1",
        "created_at": started,
        "status": status,
        "bundle": str(bundle).replace("\\", "/"),
        "commands": commands,
        "logs": logs,
        "redaction": "deterministic-default",
    }
    write_json(bundle / "manifest.json", manifest)
    render_bundle_markdown(bundle, manifest)
    print(f"[ {status} ] diagnostic bundle: {bundle}")
    return 0 if status == "PASS" else 1


def cmd_log_collect(args: list[str] | None = None) -> int:
    bundle = create_bundle_dir()
    logs = collect_configured_logs(bundle)
    manifest = {
        "schema_version": "1",
        "created_at": _dt.datetime.now().isoformat(timespec="seconds"),
        "status": "PASS",
        "bundle": str(bundle).replace("\\", "/"),
        "commands": [],
        "logs": logs,
        "redaction": "pending-summary",
    }
    write_json(bundle / "manifest.json", manifest)
    render_bundle_markdown(bundle, manifest)
    print(f"[ PASS ] log bundle: {bundle}")
    return 0


def cmd_log_summarize(args: list[str] | None = None) -> int:
    args = args or []
    if not args:
        print("Error: 사용법: .\\ysdadev.cmd log summarize <bundle>")
        return 1
    bundle = Path(args[0])
    if not bundle.exists() or not bundle.is_dir():
        print(f"Error: bundle 경로를 찾을 수 없습니다: {bundle}")
        return 1
    manifest_path = bundle / "manifest.json"
    manifest = load_json(manifest_path) or {
        "schema_version": "1",
        "created_at": _dt.datetime.now().isoformat(timespec="seconds"),
        "status": "PARTIAL",
        "bundle": str(bundle).replace("\\", "/"),
        "commands": [],
        "logs": [],
        "redaction": "deterministic-default",
    }
    render_bundle_markdown(bundle, manifest)
    print(f"[ PASS ] summarized bundle: {bundle}")
    return 0


def _unregistered(args: list[str] | None = None) -> int:
    print("Internal error: command handler is not registered.")
    return 1


COMMANDS: dict[str, CommandEntry] = {
    "info": CommandEntry(
        name="info",
        summary="Show project harness metadata and configuration details",
        requires_owner_execution=False,
        handler=cmd_info,
    ),
    "list": CommandEntry(
        name="list",
        summary="List all configured ysdadev facade commands and their gating status",
        requires_owner_execution=False,
        handler=cmd_list,
    ),
    "doctor": CommandEntry(
        name="doctor",
        summary="Run environmental diagnostics to check pre-requisites (Python, Git)",
        requires_owner_execution=False,
        handler=cmd_doctor,
    ),
    "check": CommandEntry(
        name="check",
        summary="Verify harness file completeness and clean workspace templates",
        requires_owner_execution=False,
        handler=cmd_check,
    ),
    "diagnose": CommandEntry(
        name="diagnose",
        summary="Create a prompt-ready read-only diagnostic bundle",
        requires_owner_execution=False,
        handler=cmd_diagnose,
    ),
    "log collect": CommandEntry(
        name="log collect",
        summary="Collect configured repo-local logs into an ignored transient bundle",
        requires_owner_execution=False,
        handler=cmd_log_collect,
    ),
    "log summarize": CommandEntry(
        name="log summarize",
        summary="Generate a redacted summary and fix-request prompt from a bundle",
        requires_owner_execution=False,
        handler=cmd_log_summarize,
    ),
}


def resolve_command(argv: list[str]) -> tuple[CommandEntry | None, list[str]]:
    if not argv:
        return None, []
    if len(argv) >= 2:
        two_word = f"{argv[0].lower()} {argv[1].lower()}"
        if two_word in COMMANDS:
            return COMMANDS[two_word], argv[2:]
    one_word = argv[0].lower()
    if one_word in COMMANDS:
        return COMMANDS[one_word], argv[1:]
    for entry in COMMANDS.values():
        if one_word in entry.aliases:
            return entry, argv[1:]
    return None, argv[1:]


def print_usage() -> None:
    print("사용법 (Usage):")
    print("  Windows: .\\ysdadev.cmd <command>")
    print("  POSIX:   ./ysdadev <command>")
    print("지원하는 명령어는 `.\\ysdadev.cmd list` 또는 `./ysdadev list`로 확인하세요.")


def main() -> int:
    if len(sys.argv) < 2:
        print_usage()
        return 1

    entry, args = resolve_command(sys.argv[1:])
    if not entry:
        print(f"Error: 지원하지 않는 명령어입니다: '{' '.join(sys.argv[1:])}'")
        print("지원하는 명령어는 registry-backed `list`를 확인하세요.")
        return 1
    return entry.handler(args)


if __name__ == "__main__":
    raise SystemExit(main())
