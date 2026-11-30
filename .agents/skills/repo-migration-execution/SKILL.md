---
name: repo-migration-execution
description: Execute an approved repository migration incrementally with traceable tests, benchmarks, and rollback. Use after scope and acceptance criteria are agreed.
---

# Repository migration execution

Execute only an approved migration plan. This skill does not authorize source reuse, publication, or history changes.

## Preconditions

- Read repository-specific instructions and the approved assessment.
- Confirm source revision, destination branch, scope, decisions about behavior changes, and the user's authority to use any source material reused.
- Do not treat a request to ignore licenses or attribution as authorization to disregard applicable obligations. If reuse rights or required notices are unclear, pause and ask. Preserve notices when required.
- Record initial status, branch, and remotes. Never discard unrelated work or use destructive Git operations to force a clean state.

## Execution

1. Map approved acceptance criteria to destination modules and tests. Prefer small, incremental slices over a wholesale rewrite.
2. Implement against independently documented behavior unless reuse is expressly authorized. Track provenance for reused material: source revision, paths, approval, and applicable notices.
3. Preserve observable behavior unless a documented decision authorizes change. Treat public APIs, data formats, persisted state, configuration, and error behavior as compatibility surfaces.
4. Add tests for behavior and invariants. Use differential tests only when reference execution is authorized and safe. Do not treat duplicated implementation logic as an independent oracle.
5. Run repository-prescribed checks and focused tests per slice. Record exact commands and outcomes; do not claim unrun checks passed or weaken tests to hide regressions.
6. Compare benchmarks only against the recorded baseline, with equivalent workloads and environment. Report method, repetitions, latency/throughput and relevant resource use. Treat noisy or incomparable results as inconclusive; do not claim wins from isolated microbenchmarks.
7. Review dependency/generated-file diffs, secrets, accidental imports, required notices, and repository status. Do not commit, push, publish, rewrite history, or promote branches without explicit approval.
8. Report criteria met/unmet, evidence, deviations, risks, and approvals needed at each milestone. Stop for scope changes, destructive actions, or regressions beyond agreed limits.

## Completion

Verify agreed criteria; provide exact validation evidence, known gaps, and rollback path. Engineering checks are not legal review and do not establish rights to reuse source material.
