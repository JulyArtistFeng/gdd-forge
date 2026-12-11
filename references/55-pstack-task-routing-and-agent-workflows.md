# 55 · PStack Task Routing and Agent Workflows

**Research snapshot:** 2026-12-11  
**Source:** [backnotprop/pstack](https://github.com/backnotprop/pstack), especially skills/poteto-mode and its playbooks. Snapshot tree: 9fa04c93a927f6e2adf50803acd227bfb55d77af. See reference 54 for the 24-principle distillation.

## 1. What is being adapted

PStack's central insight is not that every task needs every skill. A routing layer classifies the task, selects one fitting playbook, and invokes narrower skills only when their trigger occurs. Its current source snapshot describes 22 playbooks and a broader library of specialist skills. This is a dated source snapshot, not a permanent count.

GDD Forge uses a harness-neutral task router. It does not copy PStack command names, exact playbook text, model roster, subagent API, plugins, paths or automation assumptions.

## 2. Task router

| Task class | Route | Minimum useful workflow | Required output |
|---|---|---|---|
| Read-only question / existing-project audit | Investigation | Identify authoritative sources; trace evidence; distinguish fact, inference and unknown. | Findings with source paths, confidence and unresolved gaps. |
| New game system / feature design | Feature + Foundational Thinking | State player value; define domain/data shape, lifecycle, dependencies and acceptance criteria; design the smallest complete slice. | System spec, dependency map and testable acceptance contract. |
| Cross-system architecture | Architect | Trace callers/consumers; compare at least two shapes for high-impact boundaries; assign one owner per state. | Architecture decision record, interfaces and migration path. |
| Defect / contradiction | Bug fix + Fix Root Causes | Reproduce; locate first invalid state or source; correct the cause; add a focused regression check. | Repro, root cause, fix and regression evidence. |
| Performance / balance / tuning | Performance or Hillclimb | Freeze baseline; define metric and decision; instrument; measure limiter; change one variable; compare repeated samples. | Measurement report with environment, sample, spread and caveats. |
| Live/captured runtime symptom | Runtime / Trace Forensics | Inspect real instrumentation or trace; isolate the first fault; avoid guessing from source alone. | Evidence-backed diagnosis and reproduction. |
| Refactor / migration | Refactoring + Sequence Verifiable Units | Preserve observable behavior; map consumers; migrate all callers; delete obsolete path; verify each slice. | Change map, tests and removed legacy surface. |
| Uncertain design choice | Prototype / Arena | Build two or three bounded alternatives; define rubric before comparison; select and retain only winning elements. | Comparable prototypes, rubric and decision. |
| Parallel content or code sweep | Swarm | Partition by non-overlapping ownership; define identical output contract and per-slice checks; aggregate and independently verify. | Isolated outputs and one consolidated report. |
| Adversarial review | Interrogate | Give reviewers the intent and exact change; require executable proof for findings; re-run every accepted finding. | Verified findings only, with reproduction evidence. |
| Visual parity / presentation | Visual review | Fix reference and target conditions; compare same viewport/state; inspect readability at actual target sizes. | Side-by-side evidence and discrepancy list. |
| Skill authoring or improvement | Authoring + Eval + No-Prose principles | Identify behavior failure; edit the smallest instruction; test with blinded or representative tasks; remove redundant prose. | Skill diff, eval cases, results and known limits. |
| Long-running / multi-phase project | Figure-it-out / Multi-phase plan | Define falsifiable done predicate, scope, phases, risk-first order, checkpoint and decision log. | Phase plan, audit trail and verified milestones. |
| Resume / pause | Session pickup / Pause safely | Rebuild current state from artifacts and decisions; record branch, pending checks, blockers and safe resume point. | Handoff note with exact state and next action. |
| PR / release delivery | Babysit / Shipping | Inspect full diff, resolve review threads, verify exact head SHA and green CI, merge in dependency order, verify main after merge. | PR/release record and post-merge proof. |

Use only the route that fits. A one-line question does not need a project plan; a large multi-phase migration does.

## 3. Common workflow for non-trivial work

1. **Frame:** Restate the goal, smallest useful change, scope, constraints, risk and a falsifiable definition of done.
2. **Ground:** Inspect the real source of truth, current artifact and prior decisions. Do not rely on summaries when the file or runtime can be checked.
3. **Shape:** Name the domain/data shape, state owner, interfaces and dependencies before broad implementation.
4. **Choose work topology:** Work sequentially for tightly coupled tasks. Parallelize only independent slices with isolated writable areas. Use a bake-off for genuinely uncertain alternatives.
5. **Build the lever:** For repeated or non-trivial work, create the smallest reusable validator, generator, migration or verification tool. Do not build a framework without need.
6. **Execute in verifiable units:** Each unit has one bounded change, an explicit check and a recorded result. Do not stack unchecked changes.
7. **Challenge the result:** Inspect the actual artifact and test observable behavior. Use independent adversarial review for high-risk changes; findings survive only after reproduction.
8. **Deliver:** Report changed artifacts, exact evidence, what was not tested, assumptions, risks and next safe step.
9. **Learn:** When a mistake recurs, encode the lesson in a schema, test, lint or template rather than adding another paragraph.

## 4. Safe parallelism

Parallel work is appropriate only when slices have clear, non-overlapping ownership or when candidates write to isolated workspaces. Every worker receives:
- a self-contained goal and source-of-truth pointers;
- a precise output contract and definition of done;
- the exact files or slice it owns;
- required checks and evidence format;
- constraints on what it must not change.

The coordinator owns integration, conflict resolution and the final report. It must inspect each result and rerun checks on the integrated artifact. Do not assume a delegated agent's completion message is proof.

If the current harness has no subagent support, or work shares mutable files/state, do the work sequentially. Do not invent or assume a specific agent type, model name or orchestration tool.

## 5. TDD and verification

Use test-first when the defect has a cheap, clear, executable reproduction. Confirm the test fails for the intended reason before changing the implementation. Do not force brittle mocks, broad harness setup or expensive end-to-end tests for a small issue. Use the closest practical check and say what it cannot prove.

For design/content work, behavior tests may be paper scenarios, content-manifest assertions, quest graph traversal, deterministic simulation, blind readability review or playtest. Select the proof method that matches the claim.

## 6. Skill and workflow improvement

When an agent repeats a mistake:
- inspect actual prior failures and identify the shared mistake class;
- remove duplicated or contradictory instructions first;
- prefer architecture, schemas, validation and tests over more prose;
- add representative eval cases and compare before/after behavior;
- keep the smallest effective rule and delete stale guidance.

Do not claim an instruction is effective merely because it was added. Verify it with representative tasks and report evaluation limitations.

## 7. Harness adapter boundary

The original PStack source includes harness-specific routing, models, paths, plugins and subagent conventions. GDD Forge must translate capabilities, not copy those names. At runtime, inspect which capabilities exist (file access, shell, browser, tests, subagents, version control, app automation). Drop unsupported steps, use a safe fallback and report the limitation.

Never hardcode a specific model roster, editor, IDE, agent API, command, CI vendor or source-control host in the core workflow.

