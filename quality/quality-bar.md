# YSDA Harness Quality Bar

Defines the 5 core quality bars that govern development inside the `ysda-harness` repository, in accordance with Common §C13.

## 1. Simplicity (간결성)
- **Requirement**: No unnecessary third-party packages or complex dependencies. The `ysdadev` façade must run out-of-the-box using the standard Python library.
- **Verification**: Ensure no `pip install` is required for core local check operations.

## 2. Reproducibility (재현성)
- **Requirement**: Any developer cloning this repository must be able to verify harness compliance immediately using the project-local wrapper `.\ysdadev.cmd` or `./ysdadev`.
- **Verification**: Run `.\ysdadev.cmd doctor` to confirm the local environment meets all requirements.

## 3. Maintainability (유지보수성)
- **Requirement**: Active standards must remain versionless in the filesystem. History belongs in Git commits, tags, and `docs/harness-evolution-history.md`. No file hoarding of old versioned files.
- **Verification**: Run `.\ysdadev.cmd check` to ensure no historical versioned files remain in the active workspace.

## 4. Testability (테스트 용이성)
- **Requirement**: Devtool CLI commands must return reliable exit codes (0 for success, non-zero for failure) and clear error messages.
- **Verification**: Standard check procedures can be executed locally and headlessly.

## 5. Safety (안전성)
- **Requirement**: No remote git push operation should ever be automated or executed by the AI agent. Credentials and secrets must never be committed.
- **Verification**: Manual audit of staged files before any local commits.
