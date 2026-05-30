# Project Start Method

## Purpose

This method prevents AI-assisted development from becoming untraceable vibe coding.

The owner should know:

- what is being built
- why a key decision was made
- where the project currently is
- what must be tested
- what the next action is

## Start flow

```mermaid
flowchart TD
    A[Project purpose] --> B[Initialize harness]
    B --> C[Create STATUS dashboard]
    C --> D[Create first spec or task]
    D --> E{Architecture decision needed?}
    E -- Yes --> F[Write Proposed ADR]
    F --> G[Owner review]
    G --> H[Accept or revise ADR]
    E -- No --> I[Implementation readiness]
    H --> I
    I --> J[Goal-first implementation]
    J --> K[Test and evaluation report]
    K --> L[Update STATUS]
```

## ADR rule

Never ask the owner to choose among options without context.

Correct flow:

1. create `Status: Proposed` ADR
2. include recommendation, alternatives, comparison table, and consequences
3. owner reviews
4. update the same ADR to `Status: Accepted`
5. implement

## Decision brief rule

Every ADR should start with a short decision brief:

```markdown
## Decision brief

Recommended: <recommended option>

Why: <short reason>

Owner action: approve / revise / reject before implementation.
```

## Next action rule

If the next action is ADR review, the agent response and `STATUS.md` must show the decision brief summary. The owner should be able to approve simple decisions without opening every file.

## Documentation budget

Do not generate unlimited artifacts.

- Lite: minimum status and task tracking
- Standard: enough for a real usable app
- Full: only for assignments, patents, public frameworks, or company-grade architecture work
