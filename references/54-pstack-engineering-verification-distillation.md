# 54 · PStack Engineering Principles and Verification Distillation

**Research snapshot:** 2026-12-11  
**Source:** [backnotprop/pstack](https://github.com/backnotprop/pstack), a standalone Agent Skills mirror of [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack), authored by Poteto and maintained by backnotprop. Snapshot tree: 9fa04c93a927f6e2adf50803acd227bfb55d77af. The mirror declares MIT; verify the live license and upstream sync before redistribution or installation.

## 1. Scope and boundary

PStack is an engineering workflow and Agent Skills collection, not a game-design authority, engine, test framework or guarantee of correctness. GDD Forge remains responsible for design intent, content identity, player value, scope and acceptance criteria. The implementation workflow for the user's selected technology is responsible for proving runtime behavior.

This file distills methods in new wording. It does not copy PStack skill files, code, model assignments or harness-specific instructions. PStack does not need to be installed for GDD Forge to use these principles.

## 2. The 24 principles mapped into GDD Forge

| PStack principle | GDD Forge rule | When to apply | Evidence or artifact | Anti-pattern to avoid |
|---|---|---|---|---|
| Laziness Protocol | Prefer the smallest complete design or change; centralize decisions in one source of truth. | Any revision, refactor or scope decision. | Diff and source-of-truth map. | Adding layers, tables or options without player or production value. |
| Foundational Thinking | Define domain entities, ownership, data shape and lifecycle before detailed rules. | New system, content taxonomy or cross-document contract. | Entity model, lifecycle or data dictionary. | Writing branches and exceptions before the model is clear. |
| Redesign from First Principles | Integrate a new requirement into the coherent target design instead of bolting on another special case. | New requirements affect an existing system. | Updated target model and migration notes. | Permanent patchwork and duplicated rules. |
| Attack the Premise | When repeated fixes fail, test the shared assumption before trying another patch. | Two or more attempts fail for the same reason. | Written premise and a discriminating test. | Adding another workaround without testing the premise. |
| Subtract Before You Add | Inventory dead, duplicate and low-value material before expanding. | Content expansion, redesign, refactor or GDD growth. | Merge/delete/defer list and reduced baseline. | Treating every request as additive. |
| Minimize Reader Load | Keep one authoritative rule, concise core instructions and selectively loaded references. | Large GDDs, skills, specs and handoffs. | Source map, reference-loading plan, concise summary. | Repeating the same rule across multiple documents. |
| Outcome-Oriented Execution | Plan toward the intended final state with explicit phase boundaries. | Migrations, multi-phase projects and major rewrites. | Phase plan and exit criteria. | Shipping throwaway intermediate architectures as permanent. |
| Experience First | Prefer fewer polished, understandable player experiences over more shallow features. | Feature selection, UX, narrative and content budgets. | Player decision/value statement and review result. | Choosing convenience or content count over player experience. |
| Exhaust the Design Space | Compare two or three viable alternatives when a high-impact decision is uncertain. | Novel mechanics, progression, UI or architecture with meaningful tradeoffs. | Comparable prototypes and a decision rubric. | Endless brainstorming or building all alternatives. |
| Build the Lever | For non-trivial repeated work, create the smallest reusable generator, validator, audit or test harness. | Repeated content production, migration or verification. | Rerunnable script/tool and its output. | Manual repetition or building a framework larger than the task. |
| Model the Domain | Represent state and relationships explicitly when that removes scattered conditionals or invalid combinations. | Stateful systems and cross-file invariants. | State model, registry, typed schema or graph. | Abstraction that adds indirection without simplifying behavior. |
| Boundary Discipline | Validate untrusted inputs at system boundaries; keep internal rules simple and authoritative. | Imported data, user content, external tools and adapters. | Boundary validation and error contract. | Revalidating the same trusted data in every internal layer. |
| Type System Discipline | Use schemas, enums, stable IDs and explicit variants to make invalid states detectable. | Data contracts, content manifests and API boundaries. | Schema plus positive/negative tests. | Loose strings, ambiguous flags and silently accepted invalid combinations. |
| Make Operations Idempotent | Re-running generation, import, migration or resolution should converge to the same correct state. | Scripts, save migration, batch generation and event resolution. | Repeat-run test and recovery test. | Duplicate output, non-repeatable side effects or partial state. |
| Migrate Callers Then Delete Legacy APIs | Update every dependent document, schema, example and consumer before removing obsolete rules. | Renaming, schema changes and system redesign. | Dependency map and migration checklist. | Keeping two competing sources of truth indefinitely. |
| Separate Before Serializing Shared State | Give parallel workers isolated files, branches or workspaces; serialize only truly shared decisions. | Parallel agent work and concurrent edits. | Ownership map and isolated outputs. | Multiple agents writing the same authoritative file. |
| Prove It Works | Inspect the real deliverable and verify the behavior the user will observe. | Before declaring any task complete. | Actual artifact, command/output, screenshot, recording or review evidence. | Trusting self-report, timestamps, a passing compile or an indirect proxy. |
| Fix Root Causes | Reproduce the defect and trace it to the first invalid decision or state. | Bugs, repeated document contradictions and workflow failures. | Repro, root cause and regression check. | Hiding symptoms with guards, retries or exceptions. |
| Sequence Verifiable Units | Break broad work into small units, verify each, and only then proceed. | Large content sweeps, migrations and multi-stage implementation. | Per-unit checklist and evidence trail. | One giant batch with no intermediate proof. |
| Test Behavior, Not Implementation | Assert externally observable outcomes and invariants, not private helper calls. | Automated tests and acceptance criteria. | Behavior-focused tests derived from requirements. | Tests that pass when the user-visible behavior is broken. |
| Explain the Number | Every estimate or measurement needs a method, sample, context, uncertainty and decision relevance. | Scope estimates, probability, balance, performance and evaluation claims. | Measurement record and baseline. | Unsupported precision, unqualified averages or claims from one sample. |
| Guard the Context Window | Load only relevant sources, summarize bulk evidence and split long tasks into bounded phases. | Large projects, many files or long-running agents. | Source index, phase summaries and task boundaries. | Dumping every document into every prompt. |
| Never Block on the Human | Continue reversible, low-risk work using explicit assumptions; reserve questions for user-owned or irreversible choices. | Autonomous research, audits and reversible edits. | Assumption/decision log. | Asking permission for every reversible step or silently making irreversible choices. |
| Encode Lessons in Structure | Turn repeated corrections into schemas, tests, lints, templates or workflow gates where possible. | Repeated agent mistakes or recurring QA findings. | Enforceable check and regression fixture. | Repeating the same prose instruction without enforcement. |

## 3. Proof ladder

Report the highest evidence level actually reached. Levels are complementary, not interchangeable.

1. **Source/document proof:** inspect the real edited files, diff, links and generated artifact.
2. **Structural proof:** schema, IDs, references, coverage, invariants and consistency audits.
3. **Rule/model proof:** unit tests, deterministic simulations, probability checks or bounded state models.
4. **Integration proof:** actual selected runtime/framework loads and connects resources, data, persistence, UI and external services.
5. **Runtime proof:** launch the real application/build and exercise the feature with a reproducible setup.
6. **Human experience proof:** a reviewer/player can understand, use and evaluate the intended experience.
7. **Target-platform proof:** measure the real release build on each declared platform/device configuration.

A passing structural audit does not prove a feature works in runtime. A runtime pass does not automatically prove fun, accessibility, balance or performance at scale.

## 4. Measurement and benchmark contract

Before measuring, write down the decision the number will inform, the baseline, target, expected noise and sample unit. Record environment, build/version, hardware or device, settings, sample count, spread and observed bottleneck. Rule out cached/skipped work, errors and unrelated bottlenecks. Stop claiming an improvement when the measured difference is within noise.

For content estimates, distinguish counts from workload. A count is not an effort estimate unless uniqueness, dependencies, asset requirements, review depth and test surface are considered.

## 5. Formal/state-machine verification

Use a statechart or bounded model when a system has meaningful lifecycle states, competing events, retries, persistence or high-cost invalid transitions. Define invariants and forbidden transitions first. Keep the model bounded and explicit about assumptions. A model checker can find counterexamples within its modeled state space; it does not prove unmodeled runtime code correct.

Do not force formal methods onto simple, local behavior. A transition table and ordinary tests may be sufficient.

## 6. Adoption and compatibility

PStack's standalone mirror documents cross-harness installation and a set of 22 task playbooks and 24 principles at this snapshot. Its routing skill also contains harness-specific assumptions, model names, subagent types, paths and repository tools. GDD Forge adopts the underlying engineering methods only. It does not assume a specific agent, model, CLI, IDE, plugin, subagent interface or version-control client.

See reference 55 for the task-routing adaptation. Verify actual available capabilities at execution time and fall back to sequential work when delegation or tooling is unavailable.

