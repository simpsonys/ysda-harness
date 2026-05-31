# YSDA Harness I/O Contract

This file defines the input/output dependencies and hand-off boundaries between development phases and roles.

## Phase Flow & Contracts

```mermaid
graph TD
    A[Planner: requirements] --> B[Architect: proposed ADRs]
    B --> C[Owner: Accepted ADRs]
    C --> D[Architect: final-architecture]
    D --> E[QA: test-cases]
    E --> F[Implementer: code & tests]
    F --> G[QA: evaluation report]
    G --> H[Owner: release verification]
```

## Core Handoff Checklists

### 1. Specification Readiness
- **Inputs**: User requirements.
- **Outputs**: `spec/spec-{nnn}-*.md` file.
- **Verify**: Outlines goals, non-goals, and measurable acceptance criteria.

### 2. Architecture Readiness
- **Inputs**: Approved Specification.
- **Outputs**: `arch/adr-{nnn}-*.md` in `Proposed` state.
- **Verify**: Contains comparative analysis with at least 2 options, drivers, and consequences. Moves to `Accepted` only via explicit Owner comment.

### 3. Implementation Readiness
- **Inputs**: Approved Spec + Accepted ADRs + Test Cases + Task List.
- **Outputs**: PASS/FAIL gate transition in `STATUS.md`.
- **Verify**: The Readiness Gate (Common §C17) must pass before writing code.

### 4. Evaluation Readiness
- **Inputs**: Implemented code and tests.
- **Outputs**: `reports/eval/eval-{nnn}-*.md` or manual verification PASS log.
- **Verify**: All test cases verified, no failing unit tests, quality-bar checks completed.
