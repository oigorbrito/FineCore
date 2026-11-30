---
name: repo-migration-assessment
description: Assess a repository migration before implementation. Use to define scope, behavior to preserve, measurable acceptance criteria, baselines, and a staged plan.
---

# Repository migration assessment

Use before migrating a repository or major subsystem. This is an engineering process, not legal advice or permission to reuse source material.

## Guardrails

- Confirm the source and destination repositories, revisions, migration scope, and the user's authority to provide and use the source.
- Do not treat a request to ignore licenses or attribution as authorization to disregard applicable obligations. Do not copy source, tests, documentation, generated files, or history by default. If reuse rights or required notices are unclear, pause and ask; prefer an independently written behavior specification.
- Do not remove features, change public behavior, rewrite history, publish, push, or alter the default branch without explicit approval.
- Separate observed facts, assumptions, and recommendations; cite file paths, revisions, commands, and results for material findings.

## Assessment

1. Inspect repository status, instructions, architecture, build/test/release docs, and project structure. Do not assume neighboring-project rules apply.
2. Inventory entry points, public APIs, configuration, data formats, persistence, integrations, error behavior, security boundaries, and operational assumptions. Mark each preserve/change/drop/unknown; require approval for drops.
3. Record source revision and baseline: test commands/results, supported platforms/toolchains, representative workloads, benchmark method, latency/throughput/resource metrics, and known gaps. Never invent missing evidence.
4. Define observable acceptance criteria for behavior, compatibility, performance, security, packaging, and rollback. Resolve ambiguity with the user.
5. Compare language and architecture options only against concrete constraints: interoperability, team capability, ecosystem, deployment, safety, maintenance, measured performance, and migration cost. Do not infer rewrite benefits from microbenchmarks alone.
6. Propose staged milestones, validation, risks, rollback/stop conditions, and required approvals. Keep histories separate unless history migration is explicitly approved.

## Deliverable

Report scope and source revision, inventory, baseline evidence, acceptance criteria, risks and unknowns, staged plan, and outstanding approvals. Do not implement until requested.
