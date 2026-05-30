# Public Release Checklist

Start private. Make public only after this checklist passes.

## Remove private content

- [ ] No real KakaoTalk messages or financial raw data
- [ ] No personal paths that reveal private machine layout unless acceptable
- [ ] No company-specific internal information
- [ ] No private project notes accidentally copied from another repository
- [ ] No API keys, tokens, passwords, cookies, session data
- [ ] No screenshots with personal or company data

## Generalize wording

- [ ] Project-specific examples are marked as examples
- [ ] Personal workflow assumptions are not presented as universal truth
- [ ] Korean-first output rule is described as a default preference, not a universal requirement
- [ ] Provider-specific notes are accurate and optional

## Repository hygiene

- [ ] README explains purpose and quickstart
- [ ] License decision made
- [ ] `.gitignore` present
- [ ] No generated local build/cache artifacts
- [ ] No large binary files unless required
- [ ] All links in README work

## Publication decision

Recommended initial mode: **private**.

Public release is reasonable after the harness is sanitized and separated from private project history.
