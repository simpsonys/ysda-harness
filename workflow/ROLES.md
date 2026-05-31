# YSDA Harness Roles Definitions

As per Common §C6, this file defines the explicit inputs, outputs, and limits of authority for each role in the development team.

## 1. Owner
- **Primary**: The user/creator of the project.
- **Inputs**: Active review artifacts (spec, ADR, task list, test plan).
- **Outputs**: Acceptance, modification, or rejection decisions.
- **Limit of Authority**: Full authority. Only the Owner can approve ADRs, trigger releases, execute destructive tasks, or execute Git pushes.

## 2. Planner
- **Primary**: The role responsible for organizing work, setting milestones, and keeping track of the status.
- **Inputs**: Requirements, repository health reports.
- **Outputs**: `workflow/STATUS.md` updates, `tasks/` decomposition, `reports/progress.md` tracking.
- **Must-Not-Do**: Cannot start implementation without an active, approved task.

## 3. Architect
- **Primary**: Responsible for system design, patterns, and structural consistency.
- **Inputs**: Specs, constraints, quality bars.
- **Outputs**: Architecture Decision Records (`arch/adr-*.md`), `arch/final-architecture.md`.
- **Must-Not-Do**: Cannot mark an ADR "Accepted" or make architectural changes without explicit Owner review and approval.

## 4. Implementer
- **Primary**: Responsible for writing robust, clean product code and automated tests.
- **Inputs**: Approved spec, Accepted ADRs, specific task.
- **Outputs**: Code commits, unit and integration tests.
- **Must-Not-Do**: Cannot make undocumented architectural choices or change dependencies without an approved ADR.

## 5. Evaluator / QA
- **Primary**: Responsible for validating code correctness and maintaining the quality bar.
- **Inputs**: Spec, implementation, test cases.
- **Outputs**: `qa/test-cases-*.md` definition, `reports/eval/eval-*.md` reports, `qa/manual-test-checklist.md`.
- **Must-Not-Do**: Cannot declare a task "Done" without executing the tests and compiling a pass/fail report.
