#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YSDA Harness DevTool Façade implementation v2.8.9.
Supports local repository compliance checks, registry-backed command listing,
prompt-ready diagnostic bundles, and live log streaming.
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
import time
from dataclasses import dataclass, field
from typing import Callable


TARGET_VERSION = "2.8.9"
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
    status: str = "supported"
    reason: str = ""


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
        "canonical_name": entry.name,
        "summary": entry.summary,
        "requires_owner_execution": entry.requires_owner_execution,
        "gating": "owner-gated" if entry.requires_owner_execution else "agent-safe",
        "mapping": entry.mapping,
        "platform_constraints": entry.platform_constraints,
        "profile_constraints": entry.profile_constraints,
        "visible_in_list": entry.visible,
        "status": entry.status,
        "reason": entry.reason,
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
    show_all = "--all" in args
    as_json = "--json" in args

    visible_commands = []
    for entry in COMMANDS.values():
        if as_json:
            visible_commands.append(command_payload(entry))
        elif show_all:
            visible_commands.append(entry)
        elif entry.status == "supported" and entry.visible:
            visible_commands.append(entry)

    if as_json:
        print(json.dumps({"commands": visible_commands}, ensure_ascii=False, indent=2))
        return 0

    print("=========================================")
    print("YSDA Harness Configured Façade Commands")
    print("=========================================")
    for entry in visible_commands:
        gated = "Gated (Owner Only)" if entry.requires_owner_execution else "Agent-Safe"
        alias_text = f" aliases: {', '.join(entry.aliases)}" if entry.aliases else ""
        
        if show_all:
            status_text = f" [{entry.status.upper()}]"
            reason_text = f" (Reason: {entry.reason})" if entry.reason else ""
            print(f"  {entry.name:<18}{status_text:<14} : {entry.summary} ({gated}){alias_text}{reason_text}")
        else:
            print(f"  {entry.name:<18} : {entry.summary} ({gated}){alias_text}")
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
            if info.get("agents_md_mirror_version") != TARGET_VERSION:
                 print(f"  [ ERROR ] agents_md_mirror_version이 현재 하네스 타겟 버전({TARGET_VERSION})과 다릅니다.")
                 errors += 1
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

    print("\n6. Release/version 일관성 점검 (§C9 Freshness Pass):")
    errors += check_release_consistency(print_errors=True)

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

    # 모든 canonical COMMANDS 가 devtool.json에 들어있는지 확인하고 속성 매칭
    for name, entry in COMMANDS.items():
        if name not in configured:
            if print_errors:
                print(f"  [ ERROR ] registry command 누락 in devtool.json: {name}")
            errors += 1
            continue
        data = configured[name]
        if data.get("description") != entry.summary:
            if print_errors:
                print(f"  [ ERROR ] description drift: {name} (json: {data.get('description')} vs registry: {entry.summary})")
            errors += 1
        if bool(data.get("requires_owner_execution")) != entry.requires_owner_execution:
            if print_errors:
                print(f"  [ ERROR ] gating drift: {name}")
            errors += 1

    for name in configured:
        if name not in COMMANDS:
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


def check_release_consistency(print_errors: bool = False) -> int:
    """현재 버전이 거버넌스/추적 계층과 정합한지 점검한다 (§C9 Freshness Pass).

    버전 스탬프만 올라가고 ADR 승인/추적 문서가 비는 drift를 커밋 전에 잡는다.
    """
    errors = 0

    def emit(msg: str) -> None:
        if print_errors:
            print(msg)

    info = load_version_info() or {}
    version = info.get("harness_version") or TARGET_VERSION
    version_tag = "v" + version

    # 1) 현재 버전에 대응하는 ADR이 Accepted 인지
    arch_dir = Path("arch")
    current_adrs = (
        [p for p in sorted(arch_dir.glob("adr-*.md")) if version_tag in p.name]
        if arch_dir.exists()
        else []
    )
    if not current_adrs:
        emit(f"  [ WARN ] 현재 버전({version_tag})에 대응하는 ADR을 arch/에서 찾지 못했습니다.")
    for adr in current_adrs:
        text = adr.read_text(encoding="utf-8")
        match = re.search(r"(?im)^[-*\s]*\**\s*Status:?\**\s*([A-Za-z]+)", text)
        status = match.group(1).lower() if match else "unknown"
        if status == "accepted":
            emit(f"  [ PASS ] {adr.name} Status=Accepted")
        else:
            emit(
                f"  [ ERROR ] 현재 버전 ADR이 Accepted가 아닙니다: {adr.name} "
                f"(Status={status}). 버전 스탬프가 승인보다 앞섰습니다."
            )
            errors += 1

    # 2) 추적/이력 문서가 현재 버전을 반영하는지 (closure freshness)
    tracking_docs = [
        os.path.join("workflow", "traceability-matrix.md"),
        os.path.join("workflow", "artifact-registry.md"),
        os.path.join("reports", "progress.md"),
        os.path.join("doc", "harness-evolution-history.md"),
    ]
    for rel in tracking_docs:
        path = Path(rel)
        if not path.exists():
            emit(f"  [ ERROR ] 추적 문서 누락: {rel}")
            errors += 1
            continue
        if version in path.read_text(encoding="utf-8"):
            emit(f"  [ PASS ] {rel}에 v{version} 반영됨")
        else:
            emit(f"  [ ERROR ] {rel}에 현재 버전(v{version}) 기록이 없습니다 (closure 누락).")
            errors += 1

    if print_errors and errors == 0:
        emit("  [ PASS ] release 일관성(ADR 승인 / 추적 문서 freshness) 동기화")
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


def cmd_log_stream(args: list[str] | None = None) -> int:
    args = args or []
    source = args[0] if args else "runtime"
    
    bundle = create_bundle_dir()
    print(f"\n[ INFO ] Transient stream bundle location: {bundle.as_posix()}")
    
    started_time = _dt.datetime.now().isoformat(timespec="seconds")
    manifest = {
        "schema_version": "1",
        "created_at": started_time,
        "status": "PARTIAL",
        "bundle": str(bundle).replace("\\", "/"),
        "command": "log stream",
        "source": source,
        "filters": args[1:] if len(args) > 1 else [],
        "environment": {
            "python": sys.version.replace("\n", " "),
            "platform": sys.platform
        },
        "commands": [],
        "logs": [],
        "redaction": "deterministic-default"
    }
    write_json(bundle / "manifest.json", manifest)
    
    log_file = bundle / "logs" / "stream.log"
    print(f"[ INFO ] Streaming logs to {log_file.as_posix()}...")
    print("Press Ctrl+C to stop the stream capture and finalize the bundle.\n")
    
    # Simulating live stream until user presses Ctrl+C
    count = 0
    try:
        with open(log_file, "w", encoding="utf-8") as f:
            f.write(f"--- Live Log Stream started at {started_time} for source '{source}' ---\n")
            f.flush()
            while True:
                timestamp = _dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                # write some mockup system-neutral diagnostics to simulated stream
                msg = f"[{timestamp}] [INFO] [stream-source:{source}] simulated runtime packet check #{count}\n"
                f.write(msg)
                f.flush()
                # tee concise status to console without flooding
                if count % 5 == 0:
                    print(f"Captured {count} simulated packets... (Press Ctrl+C to stop)", end="\r")
                count += 1
                time.sleep(0.5)
    except KeyboardInterrupt:
        print("\n\n[ INFO ] KeyboardInterrupt received. Finalizing bundle gracefully...")
    except Exception as exc:
        print(f"\n[ ERROR ] Exception during stream capture: {exc}")
        manifest["status"] = "FAIL"
        manifest["error"] = str(exc)
        
    ended_time = _dt.datetime.now().isoformat(timespec="seconds")
    manifest["ended_at"] = ended_time
    if manifest["status"] != "FAIL":
        manifest["status"] = "PASS"
    manifest["exit_reason"] = "user_interrupt"
    
    # write size stats
    log_size = log_file.stat().st_size if log_file.exists() else 0
    manifest["logs"].append({
        "source": "simulated_stream",
        "path": str(log_file).replace("\\", "/"),
        "size_bytes": log_size,
        "line_count": count
    })
    
    write_json(bundle / "manifest.json", manifest)
    
    try:
        render_bundle_markdown(bundle, manifest)
        print(f"[ PASS ] Stream bundle finalized. Size stats: {log_size} bytes, {count} lines.")
        print(f"[ PASS ] Summary: {bundle}/diagnostic-summary.md")
        print(f"[ PASS ] Next Action Suggestion: .\\ysdadev.cmd log summarize {bundle.as_posix()}\n")
    except Exception as exc:
        print(f"[ PARTIAL ] Failed to generate summaries, keeping raw logs. Error: {exc}")
        return 1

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


def _unsupported_handler(args: list[str] | None = None) -> int:
    print("=========================================")
    print("[ UNSUPPORTED ] This command is not implemented on this project profile.")
    print("=========================================")
    return 1


def _not_applicable_handler(args: list[str] | None = None) -> int:
    print("=========================================")
    print("[ NOT APPLICABLE ] This command is not applicable to this project profile.")
    print("=========================================")
    return 0


COMMANDS: dict[str, CommandEntry] = {
    "info": CommandEntry(
        name="info",
        summary="Show project harness metadata and configuration details",
        requires_owner_execution=False,
        handler=cmd_info,
        status="supported",
    ),
    "list": CommandEntry(
        name="list",
        summary="List all configured ysdadev facade commands and their gating status",
        requires_owner_execution=False,
        handler=cmd_list,
        status="supported",
    ),
    "doctor": CommandEntry(
        name="doctor",
        summary="Run environmental diagnostics to check pre-requisites (Python, Git)",
        requires_owner_execution=False,
        handler=cmd_doctor,
        status="supported",
    ),
    "check": CommandEntry(
        name="check",
        summary="Verify harness file completeness and clean workspace templates",
        requires_owner_execution=False,
        handler=cmd_check,
        status="supported",
    ),
    "diagnose": CommandEntry(
        name="diagnose",
        summary="Create a prompt-ready read-only diagnostic bundle",
        requires_owner_execution=False,
        handler=cmd_diagnose,
        status="supported",
    ),
    "log collect": CommandEntry(
        name="log collect",
        summary="Collect configured repo-local logs into an ignored transient bundle",
        requires_owner_execution=False,
        handler=cmd_log_collect,
        status="supported",
    ),
    "log stream": CommandEntry(
        name="log stream",
        summary="Start live reproduction logging to a transient bundle",
        requires_owner_execution=False,
        handler=cmd_log_stream,
        status="supported",
    ),
    "log summarize": CommandEntry(
        name="log summarize",
        summary="Generate a redacted summary and fix-request prompt from a bundle",
        requires_owner_execution=False,
        handler=cmd_log_summarize,
        status="supported",
    ),
    "build": CommandEntry(
        name="build",
        summary="Build artifact/profile/variant",
        requires_owner_execution=False,
        handler=_unsupported_handler,
        status="unsupported",
        reason="This is a standards-only canonical repository. Product build tools are not implemented.",
    ),
    "clean": CommandEntry(
        name="clean",
        summary="Remove build/cache only (no source/data)",
        requires_owner_execution=False,
        handler=_unsupported_handler,
        status="unsupported",
        reason="This is a standards-only canonical repository. Product clean tools are not implemented.",
    ),
    "test unit": CommandEntry(
        name="test unit",
        summary="Run unit tests",
        requires_owner_execution=False,
        handler=_unsupported_handler,
        status="unsupported",
        reason="Tests are limited to compliance checks in this repo.",
    ),
    "test smoke": CommandEntry(
        name="test smoke",
        summary="Run smoke tests",
        requires_owner_execution=False,
        handler=_unsupported_handler,
        status="unsupported",
        reason="Tests are limited to compliance checks in this repo.",
    ),
    "test localhost": CommandEntry(
        name="test localhost",
        summary="Run local web smoke tests",
        requires_owner_execution=False,
        handler=_unsupported_handler,
        status="unsupported",
        reason="Tests are limited to compliance checks in this repo.",
    ),
    "device list": CommandEntry(
        name="device list",
        summary="List connected devices / check connectivity",
        requires_owner_execution=False,
        handler=_not_applicable_handler,
        status="not_applicable",
        reason="This repository has no device/package runtimes.",
    ),
    "device doctor": CommandEntry(
        name="device doctor",
        summary="Check device connectivity diagnostics",
        requires_owner_execution=False,
        handler=_not_applicable_handler,
        status="not_applicable",
        reason="This repository has no device/package runtimes.",
    ),
    "device connect": CommandEntry(
        name="device connect",
        summary="Connect to a specific device/emulator",
        requires_owner_execution=True,
        handler=_not_applicable_handler,
        status="not_applicable",
        reason="This repository has no device/package runtimes.",
    ),
    "package status": CommandEntry(
        name="package status",
        summary="Check if package is installed / version",
        requires_owner_execution=False,
        handler=_not_applicable_handler,
        status="not_applicable",
        reason="This repository has no device/package runtimes.",
    ),
    "package uninstall": CommandEntry(
        name="package uninstall",
        summary="Remove package from device (destructive)",
        requires_owner_execution=True,
        handler=_not_applicable_handler,
        status="not_applicable",
        reason="This repository has no device/package runtimes.",
    ),
    "install": CommandEntry(
        name="install",
        summary="Install local artifact/profile to device/runtime",
        requires_owner_execution=True,
        handler=_not_applicable_handler,
        status="not_applicable",
        reason="This repository has no device/package runtimes.",
    ),
    "install clean": CommandEntry(
        name="install clean",
        summary="Uninstall existing package then install (destructive)",
        requires_owner_execution=True,
        handler=_not_applicable_handler,
        status="not_applicable",
        reason="This repository has no device/package runtimes.",
    ),
    "test device": CommandEntry(
        name="test device",
        summary="Device/instrumented checks",
        requires_owner_execution=True,
        handler=_not_applicable_handler,
        status="not_applicable",
        reason="This repository has no device/package runtimes.",
    ),
    "run": CommandEntry(
        name="run",
        summary="Launch app/process/profile",
        requires_owner_execution=True,
        handler=_not_applicable_handler,
        status="not_applicable",
        reason="This repository has no device/package runtimes.",
    ),
    "release prepare": CommandEntry(
        name="release prepare",
        summary="Local release readiness checks",
        requires_owner_execution=True,
        handler=_unsupported_handler,
        status="unsupported",
        reason="This is a standards-only canonical repository. Product release tools are not implemented.",
    ),
    "release verify": CommandEntry(
        name="release verify",
        summary="Verify local release checklist without upload",
        requires_owner_execution=False,
        handler=_unsupported_handler,
        status="unsupported",
        reason="This is a standards-only canonical repository. Product release tools are not implemented.",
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
