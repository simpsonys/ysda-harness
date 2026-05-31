# Prompt: Apply Harness v2.8 ysdadev to YSDA Notify Capture

Context:
- The project has completed rename-related changes from the previous app name to `YSDA Notify Capture`.
- Before git push, apply the latest YSDA Init Harness v2.8 delta and add the user-facing `ysdadev` project-local DevTool façade.
- This is an Android project. Do not assume package id, activity name, Gradle module, APK path, or variant; discover them from the repository.

Input standard:
- Use `ysda_project_init_harness_standard_v2_8_ysdadev.md` as the harness reference.
- Do not load unrelated old project docs unless needed to avoid conflicts.

Hard constraints:
- Do not push.
- Do not change product behavior except what is necessary to reflect the already-completed rename and harness/devtool adoption.
- Do not add unnecessary dependencies.
- Do not mark Proposed ADRs as Accepted without owner approval.
- Do not invent commands. `ysdadev` must expose only commands that are actually configured and valid.
- Device/install/run commands are owner-facing. Configure them, but execute them only because this task explicitly asks for build/install/run validation.

Tasks:
1. Inspect current repository state.
   - Summarize existing uncommitted changes.
   - Identify existing harness version/artifacts and what needs v2.8 delta update.
   - Identify Android Gradle module, package id/applicationId, launcher activity if available, and debug APK output path.

2. Apply harness v2.8 delta.
   - Update/create `AGENTS.md`, `workflow/STATUS.md`, `workflow/ROLES.md`, `workflow/IO-CONTRACT.md`,
     `workflow/artifact-registry.md`, `workflow/traceability-matrix.md`, `quality/quality-bar.md`,
     `reports/progress.md`, `reports/qna-log.md` only as needed.
   - Preserve project-specific existing content. Do not wipe useful project history.
   - Keep owner-facing dashboard Korean-first.

3. Add project-local `ysdadev`.
   - Create/update:
     - `.ysda-harness/devtool.json`
     - `.ysda-harness/devtool.md`
     - `scripts/ysdadev.py`
     - `ysdadev.cmd`
     - `ysdadev` if useful
   - Implement at least:
     - `ysdadev list`
     - `ysdadev doctor`
     - `ysdadev build`
     - `ysdadev test unit` if a valid unit-test command exists
     - `ysdadev install`
     - `ysdadev run`
   - Android mapping guideline:
     - build: Gradle debug build, usually `gradlew.bat assembleDebug`
     - test unit: Gradle debug unit test if available, usually `gradlew.bat testDebugUnitTest`
     - install: `adb install -r <debug-apk>`
     - run: prefer launcher activity from manifest if reliable; otherwise use `adb shell monkey -p <package> 1`
   - `ysdadev list` must show actual supported commands.
   - Unsupported commands must fail clearly.

4. Update `.gitignore`.
   - Add YSDA local devtool runtime ignore:
     - `.ysda-harness/local/`
     - `.ysda-harness/tmp/`
     - `.ysda-harness/run/`
     - `.ysda-harness/cache/`
     - `.ysda-harness/*.local.json`
     - `.ysda-harness/*-local.json`
     - `*.ysdadev.log`
     - `ysdadev-*.log`
   - Do not ignore committed devtool artifacts:
     - `.ysda-harness/devtool.json`
     - `.ysda-harness/devtool.md`
     - `scripts/ysdadev.py`
     - `ysdadev.cmd`
     - `ysdadev`

5. Validate.
   Run through the project-local façade:
   - `ysdadev list`
   - `ysdadev doctor`
   - `ysdadev build`
   - `ysdadev test unit` if configured
   - `ysdadev install`
   - `ysdadev run`

6. Update project status.
   - Update `workflow/STATUS.md` with harness v2.8 / ysdadev readiness.
   - Update `reports/progress.md` with validation results.
   - Update `.ysda-harness/devtool.md` with actual commands and notes.

Final response format:
- 수정한 파일
- 현재 상태
- 검증 결과
- 다음 액션
- Suggested commit message

Keep output compact. Do not paste full logs unless a command failed.
