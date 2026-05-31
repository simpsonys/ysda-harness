#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YSDA Harness DevTool Façade implementation v2.8.7
Supports local repository compliance checks and metadata display.
"""

import os
import sys
import json
import subprocess
import re

def load_version_info():
    version_path = os.path.join(".ysda-harness", "harness-version.json")
    if not os.path.exists(version_path):
        return None
    try:
        with open(version_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None

def load_devtool_json():
    devtool_path = os.path.join(".ysda-harness", "devtool.json")
    if not os.path.exists(devtool_path):
        return None
    try:
        with open(devtool_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None

def cmd_info():
    info = load_version_info()
    if not info:
        print("Error: .ysda-harness/harness-version.json 파일을 찾을 수 없거나 올바르지 않습니다.")
        sys.exit(1)
    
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

def cmd_list():
    devtool = load_devtool_json()
    if not devtool:
        print("Error: .ysda-harness/devtool.json 파일을 찾을 수 없거나 올바르지 않습니다.")
        sys.exit(1)
    
    print("=========================================")
    print("YSDA Harness Configured Façade Commands")
    print("=========================================")
    for cmd_name, cmd_data in devtool.get("commands", {}).items():
        gated = "Gated (Owner Only)" if cmd_data.get("requires_owner_execution", False) else "Agent-Safe"
        print(f"  {cmd_name:<10} : {cmd_data.get('description', '')} ({gated})")
    print("=========================================")

def cmd_doctor():
    print("=========================================")
    print("YSDA Environment Diagnostics (doctor)")
    print("=========================================")
    
    # Check Python version
    py_ver = sys.version_info
    py_ver_str = f"{py_ver.major}.{py_ver.minor}.{py_ver.micro}"
    if py_ver.major == 3 and py_ver.minor >= 8:
        print(f"[ PASS ] Python Version: {py_ver_str} (>= 3.8)")
    else:
        print(f"[ FAIL ] Python Version: {py_ver_str} (Python 3.8+ 이상이 필요합니다.)")
    
    # Check Git CLI
    try:
        git_ver = subprocess.check_output(["git", "--version"], stderr=subprocess.STDOUT).decode("utf-8").strip()
        print(f"[ PASS ] Git Command: {git_ver}")
    except Exception:
        print("[ FAIL ] Git Command: 'git' 명령어를 실행할 수 없습니다. Git 설치 및 PATH를 확인하세요.")
        
    print("=========================================")

def cmd_check():
    print("=========================================")
    print("YSDA Repository Compliance Checker (check)")
    print("=========================================")
    
    required_files = [
        # Root files
        "AGENTS.md",
        "README.md",
        # Workflow files
        os.path.join("workflow", "STATUS.md"),
        os.path.join("workflow", "ROLES.md"),
        os.path.join("workflow", "IO-CONTRACT.md"),
        os.path.join("workflow", "artifact-registry.md"),
        os.path.join("workflow", "traceability-matrix.md"),
        # Quality files
        os.path.join("quality", "quality-bar.md"),
        # Reports files
        os.path.join("reports", "progress.md"),
        os.path.join("reports", "qna-log.md"),
        # Harness local configuration files
        os.path.join(".ysda-harness", "harness-version.json"),
        os.path.join(".ysda-harness", "invocation-prompts.md"),
        os.path.join(".ysda-harness", "devtool.json"),
        os.path.join(".ysda-harness", "devtool.md"),
        # Standards files
        os.path.join("standards", "ysda-harness-common.md"),
        os.path.join("standards", "ysda-project-init-harness-standard.md"),
        os.path.join("standards", "ysda-existing-project-harness-adoption-standard.md")
    ]
    
    warnings = 0
    errors = 0
    
    # 1. Check required files existence
    print("1. 필수 하네스 구성 파일 점검:")
    for filepath in required_files:
        if os.path.exists(filepath):
            print(f"  [ PASS ] {filepath}")
        else:
            print(f"  [ ERROR ] 필수 파일 누락: {filepath}")
            errors += 1
            
    # 2. Check JSON parsing of harness-version.json
    print("\n2. 메타데이터 설정 파일 점검:")
    info = load_version_info()
    target_version = "2.8.7"
    if info:
        print("  [ PASS ] .ysda-harness/harness-version.json 파싱 완료")
        if info.get("harness_version") == target_version:
            print(f"  [ PASS ] Harness 버전: {info.get('harness_version')}")
        else:
            print(f"  [ WARN ] Harness 버전 정보 불일치: {info.get('harness_version')} (v{target_version} 권장)")
            warnings += 1
        
        # v2.8.7 Taxonomy check
        if "adoption_depth" in info:
            print(f"  [ PASS ] adoption_depth 필드 존재: {info.get('adoption_depth')}")
        else:
            print("  [ ERROR ] adoption_depth 필드가 누락되었습니다. (v2.8.7 핵심)")
            errors += 1
            
        if "agents_md_mirror_version" in info:
            print(f"  [ PASS ] agents_md_mirror_version 필드 존재: {info.get('agents_md_mirror_version')}")
        else:
            print("  [ ERROR ] agents_md_mirror_version 필드가 누락되었습니다. (v2.8.7 핵심)")
            errors += 1

        if info.get("applied_mode") == "self-hosted":
            print(f"  [ PASS ] 적용 모드: {info.get('applied_mode')}")
        else:
            print(f"  [ ERROR ] 적용 모드 오류: {info.get('applied_mode')} ('self-hosted'여야 합니다.)")
            errors += 1
    else:
        print("  [ ERROR ] .ysda-harness/harness-version.json 파일이 존재하지 않거나 JSON 형식이 아닙니다.")
        errors += 1

    # 3. Check AGENTS.md mirror marker
    print("\n3. AGENTS.md 미러 마커 점검:")
    if os.path.exists("AGENTS.md"):
        try:
            with open("AGENTS.md", "r", encoding="utf-8") as f:
                content = f.read()
                marker_match = re.search(r"<!-- ysda-runtime-mirror: Common v([\d\.]+) \(C31/C9/C20/C19\) -->", content)
                if marker_match:
                    mirror_ver = marker_match.group(1)
                    print(f"  [ PASS ] 미러 마커 발견: v{mirror_ver}")
                    if info and mirror_ver != info.get("agents_md_mirror_version"):
                        print(f"  [ ERROR ] 메타데이터와 미러 버전 불일치: 메타{info.get('agents_md_mirror_version')} vs 미러{mirror_ver}")
                        errors += 1
                else:
                    print("  [ ERROR ] AGENTS.md 상단에 필수 미러 마커가 누락되었습니다.")
                    errors += 1
        except Exception as e:
            print(f"  [ ERROR ] AGENTS.md 읽기 실패: {str(e)}")
            errors += 1
    else:
        print("  [ ERROR ] AGENTS.md 파일이 없습니다.")
        errors += 1

    # 4. Check legacy templates/zips in active tree
    print("\n4. 과거 버전 템플릿/Clutter 찌꺼기 존재 여부 점검:")
    clutter_paths = [
        "templates",
        os.path.join("prompts", "ysda_notify_capture_harness_v2_8_apply_prompt.md"),
        "docs" # v2.8.7 renames docs to doc
    ]
    
    for path in clutter_paths:
        if os.path.exists(path):
            if path == "docs":
                print(f"  [ ERROR ] v2.8.7 규정 위반: 'docs' 폴더가 존재합니다. 'doc'으로 이름 변경이 필요합니다.")
            else:
                print(f"  [ ERROR ] 오래된 템플릿/Clutter 잔존: '{path}' (반드시 삭제해야 합니다.)")
            errors += 1
        else:
            print(f"  [ PASS ] 오래된 잔여 파일 없음: '{path}'")
            
    print("\n=========================================")
    print(f"점검 결과 - 에러: {errors}건, 경고: {warnings}건")
    if errors > 0:
        print("[ RESULT ] 저장소가 하네스 표준에 어긋나 있습니다. 에러 항목을 해결하세요.")
        print("=========================================")
        sys.exit(1)
    else:
        print(f"[ RESULT ] 저장소가 YSDA Harness v{target_version} 표준을 완벽히 충족합니다! (PASS)")
        print("=========================================")
        sys.exit(0)


def main():
    if len(sys.argv) < 2:
        print("사용법 (Usage):")
        print("  Windows: .\\ysdadev.cmd [info | list | doctor | check]")
        print("  POSIX:   ./ysdadev [info | list | doctor | check]")
        sys.exit(1)
        
    cmd = sys.argv[1].lower()
    if cmd == "info":
        cmd_info()
    elif cmd == "list":
        cmd_list()
    elif cmd == "doctor":
        cmd_doctor()
    elif cmd == "check":
        cmd_check()
    else:
        print(f"Error: 지원하지 않는 명령어입니다: '{cmd}'")
        print("지원하는 명령어: info, list, doctor, check")
        sys.exit(1)

if __name__ == "__main__":
    main()
