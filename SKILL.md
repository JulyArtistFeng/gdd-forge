---
name: gdd-forge
description: "Create, revise and audit game design documents, narrative scripts, content specifications and production handoffs. Use for game mechanics, balance, story/quests/dialogue, content differentiation, localization, open-source research, scope planning, document redundancy/history cleanup and design QA. Adapt to the user's genre, stage and approved technology. Design/documentation by default; implement games only when explicitly requested."
---

# GDD Forge v5.8.0

Turn design intent into traceable, testable artifacts. A complete-looking document is not a proven game. Preserve user canon, label assumptions, and deliver the requested artifact rather than merely describing a workflow.

## 1. Intake and applicability

Before editing, read the user's identified sources and current authoritative files. Inventory versions, decisions and dependents. Separate **canon**, **inference**, **proposal** and **open question**; label untested numbers `[PH]` with units, rationale and a validation path. Never silently reconcile conflicting canon.

Establish genre, player experience, stage, approved platforms, team/time, available tools and technology/platform decision status. Record technology and target platforms separately as undecided, proposed, approved or locked; a candidate platform is not an approved target. For an underspecified reversible choice, state a reasonable assumption and proceed. Ask only for genuinely blocking information; reuse known context.

Select the smallest useful documentation profile:
- **Concept:** fantasy, fun hypothesis, pillars, loops, risks and decisions.
- **Prototype:** executable rules, a worked round/example and falsifiable test.
- **Vertical slice:** compact GDD, bounded content, state/data contracts and acceptance.
- **Production:** canonical GDD, content/narrative specifications, schemas, handoff and QA, scaled to the approved scope.

Treat genre and feature modules as opt-in. Do not add combat, Bosses, companions, mounts, progression auras, disasters, story, bilingual text or mobile support merely because a reference describes them. A noncombat puzzle or rhythm game can be complete without them. If a schema assumes an absent feature, use its explicit applicability policy or report it as inapplicable; never invent content to satisfy an auditor.

Default to design/documentation. Do not implement game code, create scenes, install dependencies or modify a game repository without authorization. An authorized Skill maintenance task may edit its own repository.

## 2. Core design loop

1. State a one-sentence fun hypothesis and the player decisions that test it.
2. Define moment, session and long-term loops only where relevant; describe inputs, rules, resources, feedback, failure, retry and accessibility.
3. Specify state ownership, transitions, invariants, save/load behavior and edge cases in technology-independent terms. Give each temporary clue, pending request or queued effect a consumption/cancellation rule and a finite exit when no further input arrives; replay that no-input path as well as the success path.
4. Make content mechanically or dramatically distinct. Names, elements, palettes and damage multipliers alone do not create different decisions. Compare the closest sibling and merge duplicates where appropriate.
5. Model relevant economy/progression sources and sinks. Distinguish arithmetic, simulation, paper play, human playtest and runtime proof.
6. Deliver one concrete playable example before bulk generation. Include expected behavior and a test that can fail. Cross-check its arithmetic, resource conservation and state transitions against the proposed rules. A tutorial/test must isolate its intended decision: check whether a simpler action can satisfy it without using the target mechanic. Label calculations separately from runtime proof.

For timing-sensitive designs, name the authoritative clock and units. Matching windows, automatic expiry and no-input outcomes must use the same time domain. Apply any calibration/offset transformation consistently to input selection, judgment and expiry; verify positive and negative offsets at both window boundaries so a valid input cannot be discarded before its corrected deadline.

## 3. Narrative and dialogue

Use only when narrative is requested or present. Scale N0–N3 to the task; a short scene does not require a production bible.
- **N0:** theme question, tone, player fantasy and dramatic promise.
- **N1:** canon/timeline, protagonist agency, antagonist's independent plan, chapter causality, character arcs and setup/payoff.
- **N2:** actual playable scenes, quests, dialogue, triggers, choices, flags, consequences and recovery paths.
- **N3:** coverage, continuity, voice, localization, read-aloud, native review and in-game verification.

When asked for a script or dialogue, write the actual text. A template, outline or promise to write later is insufficient. Report what remains a sample rather than claiming full-story completion.

Connect beats through cause and cost: entry → goal → opposition → turn → choice → consequence → changed exit state. “Defeat Boss → next map” alone is not a causal arc. Define an antagonist's actions even if the player never intervenes; use an opposing force instead when the genre has no personified villain.

Track each speaker's desire, contradiction, rhythm, vocabulary, address terms and knowledge boundary at that story state. Write subtext through action and withholding. Give choices immediate feedback and meaningful later echoes; expose prerequisite flags and mutually exclusive outcomes. Replay every authored branch from its actual entry state. Track which evidence, items and knowledge each route produces; a later option cannot require an artifact absent on that route. Align scene-summary choices with the actual dialogue choices, and provide an explicit conversion/recovery if they differ. Check anonymized voice, read-aloud, function, skip, branch echo and continuity. Do not claim an independent or native review that did not happen.

For localization, preserve stable keys, glossary, facts, choice effects, placeholders and speaker intent. Adapt English for natural voice rather than mechanically translating Chinese. Show paired text when requested; compare each translation's mechanical cost and consequence, not just its literal nouns. Define count/plural and interpolation boundaries for placeholders. Report key/placeholder verification separately from editorial quality.

## 4. Technology-neutral project architecture

Do not silently select or lock an engine, language, framework or vendor. Use decision states **undecided / proposed / approved / locked**. Respect an approved stack; neutrality does not require reopening a settled choice.

Keep requirements in terms of behavior, state/data ownership, contracts and acceptance. For an open choice, compare plausible candidates against actual requirements, integration cost and tool capability; mark version/platform claims pending verification. Load technology-specific details only for a selected stack or an explicit comparison. Use [reference 56](references/56-technology-neutral-project-architecture.md) and its technology-profile schema when a formal decision record is useful.

## 5. Scope and AI deliverability gate

Before large batches or scope increases, inventory the current baseline and dependencies. Explore **reuse/merge/defer** before net-new content; there are no universal limits for maps, characters, quests, systems or documents.

Evaluate player value, uniqueness, content/asset cost, integration, context load, test surface and maintenance. Preserve the full vision while distinguishing committed scope from deferred ideas. Record increases, benefits, costs and any offsetting reductions; never silently delete approved content.

For solo/AI work, do not promise completion from “AI is fast.” Use the actual tools, task boundaries and verification capacity. Sequence P0–P3 slices with inputs, output paths, dependencies, owner/tool, acceptance, failure/recovery and exit criteria. Estimate ranges with confidence and unresolved risks. Use [reference 57](references/57-scope-and-ai-deliverability-management.md) for production baselines and major changes.

Before publishing a numeric plan, recompute every displayed subtotal, total, buffer and unit conversion from the actual rows. Compare committed work plus contingency with the stated available capacity; hypotheses still need correct arithmetic. Where a calculation tool is available, use it for these sums and retain the inputs/result. Distinguish computed totals from unmeasured task estimates.

## 6. Research and rights

Verify recommendations against current primary sources when browsing is allowed. Read the actual license file, repository/release activity and compatibility evidence; metadata and historical star counts are insufficient. Record exact URL/path or revision, retrieval date, verified facts, unknowns, fit, integration cost and recommendation class: **ADOPT / ADAPT / DISTILL / STUDY_ONLY / REJECT**.

If browsing is forbidden or unavailable, label candidates **unverified**, do not invent current stars/activity/licenses, and give a verification plan. A historical ledger is a discovery list, not current evidence. Do not install multiple frameworks merely because they are popular.

Distinguish learning a pattern from copying source or expression. Separate code, assets, music and story rights. Unclear-license/decompilation repositories provide no default permission for commercial reuse. Offer original designs and verified alternatives. Consult [reference 52](references/52-open-source-reference-distillation.md) selectively.

## 7. Conditional reference routing

Read only the modules needed for the task; do not load the full pack.

| User's actual feature/task | Read |
|---|---|
| Audit applicability, platform decisions or manifest migration | [58](references/58-applicability-and-platform-contracts.md) |
| Document redundancy, historical residue or current-only developer handoff | [59](references/59-document-hygiene-and-current-baseline.md) |
| Boss visual identity and readable mechanics | [43](references/43-boss-visual-hierarchy.md), [47](references/47-boss-encounter-and-hunt-knowledge.md) |
| World-visible equipment, transport and VFX | [44](references/44-equipment-manifestation-and-combat-vfx.md) |
| Recurring event lifecycle and persistent recovery | [45](references/45-world-event-lifecycle-and-boss-resolution.md), [51](references/51-world-state-and-regional-recovery.md) |
| Enemy taxonomy and combat AI | [46](references/46-enemy-combat-identity-and-ai.md) |
| Approved region-exclusive companions/mutation | [48](references/48-regional-mythic-companion-and-mutation.md) |
| Narrative architecture, playable quests and coverage | [49](references/49-narrative-story-quest-production.md) |
| Dialogue voices and localization | [50](references/50-dialogue-voice-and-localization-qa.md) |
| Adaptive music for declared events/platforms | [53](references/53-adaptive-music-and-audio-state-machine.md) |
| Implementation evidence or repository maintenance | [54](references/54-pstack-engineering-verification-distillation.md), [55](references/55-pstack-task-routing-and-agent-workflows.md) |

References describe specialized contracts, not permission to override user canon. Event resolution uses the project's approved trigger, which may be a repair, quest or Boss victory. A permanent resolution must work from every prior state, clear active effects/timers and survive save/load. Turn-based telegraphs communicate turn/target information rather than real-time dodge windows. Approved platform identity and gameplay invariants remain consistent; resource budgets apply only to actual target platforms.

### PStack-derived task routing

For non-trivial engineering/QA work, choose the relevant investigation, design, bug, refactor, prototype, measurement, evaluation or release route from reference 55. State a falsifiable definition of done, verify each useful slice, and inspect the final artifact. Use only available harness capabilities; work sequentially when appropriate. Never copy Cursor-specific commands, model names, agent types, plugins or path conventions into the core workflow.

## 8. Verification and handoff

Run only applicable audits under `scripts/`; see the repository README for commands and `evals/README.md` for Skill evaluation. Schema/audit passes prove selected structural properties, not narrative appeal, fair mechanics, native fluency, balance, fun or performance.

For document revision, cleanup or developer handoff, follow [reference 59](references/59-document-hygiene-and-current-baseline.md): classify authoritative sources, summaries and generated views; scan redundancy/history, inspect evidence, edit a bounded plan, verify preserved contracts and regenerate dependents. Deliver current rules without obsolete names, superseded alternatives or revision debate. Keep necessary point-of-use constraints and intentional generated copies; similarity alone never authorizes deletion. Keep cleanup history outside the first-development document bundle. A cleanup request authorizes routine verified edits; do not repeatedly seek approval for reversible changes already in scope.

For a delivery:
- State what changed and why, referencing canonical paths and affected dependencies.
- Include concrete artifacts/examples and acceptance results with method and limitations.
- Separate **complete, proposed, unverified, blocked and out of scope**.
- Distinguish structural checks, design/editorial review, paper simulation, human playtest and in-engine/device proof.
- Update authoritative sources in place and regenerate dependent views when authorized; list any unresolved conflicts.

For Skill maintenance, freeze task prompts before tuning, compare baseline/candidate outputs with identical conditions, retain raw outputs and evidence-backed judgments, and run adversarial regression tests. Do not use keyword presence or a green structural CI as proof of generated-output quality.
