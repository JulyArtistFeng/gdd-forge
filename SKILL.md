---
name: gdd-forge
description: "Create, revise and audit production-ready game design documents and content specifications. Covers game systems, balance, narrative N0-N3, quests/dialogue, NPC/species anatomy, pets/enemies/Bosses, skill/item differentiation, world-visible equipment, combat VFX, regional events, bilingual localization, source governance, adaptive music, technology-neutral project planning, scope control and evidence-based engineering workflows. Design/documentation only by default; does not implement the game."
license: MIT
version: 5.6.0
---

# GDD Forge v5.6.0

Evidence-driven game design, content production and documentation QA. The Skill turns design intent into traceable, testable deliverables without confusing a complete-looking document with a proven game.

> Every design decision is a hypothesis. Preserve user canon, expose assumptions, and define how proposals will be tested.

## 1. Scope and non-goals

Default responsibilities:
- Design and revise GDDs, Content Bibles, narrative bibles, implementation specifications, data schemas, production plans and QA reports.
- Design systems, rules, balance hypotheses, content identities, visual/audio behavior and localization.
- Audit existing projects and synchronize dependent documents and data.

Do **not** silently implement game code, build engine scenes, create a playable game or change the user's project repository. Switch to implementation only when the user explicitly asks for it.

Do not claim that a document is "industry-ready", fun, balanced, visually readable or production-complete solely because it is long, fields are populated or scripts pass.

## 2. Project intake and source governance

Before editing an existing project:
1. Inspect the exact source archives/files the user identifies. Inventory versions, canonical docs, data tables, scripts, generated artifacts, decisions and dependencies.
2. Establish one source of truth for each fact. Record source path, version, authority, status and downstream dependents.
3. Separate:
   - **Canon**: explicit user decisions or confirmed project rules.
   - **Inference**: a reasoned interpretation of source material.
   - **Proposal**: new design recommendation, labeled `[PH]` if numeric or awaiting playtest.
   - **Assumption/Open question**: unresolved, with impact and owner.
4. Preserve old decisions unless the user authorizes a change. Never silently reconcile conflicting facts.
5. Build a change-impact graph; update every dependent GDD section, content table, implementation rule, UI/audio/localization string, save schema and test.
6. Prefer in-place updates to authoritative files. Generated combined documents must be rebuilt from canonical sources.
7. Establish a project profile: project stage, target platforms, constraints, team/tool capability and technology decision status. Do not silently select or lock an engine, language, framework or vendor.
8. Before expanding a production-scale design, create a project-specific scope baseline. Inventory existing content, estimate dependencies and test surface, and identify reuse/merge/defer options before adding net-new scope.

Ask at most one blocking question per turn. Reuse known context rather than making the user repeat it.

## 3. Choose the right documentation profile

- **Concept**: core fantasy, fun hypothesis, pillars, audience, risk list and decision ledger.
- **Prototype**: compact GDD, core-loop/system cards, paper prototype and test hypotheses.
- **Vertical slice**: GDD, slice content pack, critical implementation contracts, narrative sample and acceptance tests.
- **Production**: GDD, Content Bible, implementation spec, narrative bible, entry/handoff card, schemas, validation reports and change ledger.

Do not force a four-book production pack on a small prototype. Do not downgrade a large project when the user asks for a complete design. Match documentation depth and reference loading to project stage, risk and immediate task.

## 4. Design workflow

### 4.1 Concept and player experience
- State the fun hypothesis in one sentence.
- Derive 3–5 design pillars and explicit anti-pillars.
- Define moment-to-moment, session and long-term loops.
- For every system, state the player decision it creates, why that decision is interesting, inputs/outputs, constraints, failure states and dependencies.
- Compare reference games by mechanism and player experience, not by surface reskin.

### 4.2 Systems and balance
- Model resource sources and sinks.
- Give every numeric value a rationale, unit, scope, owner and validation path.
- Mark untested tuning as `[PH]`; never present it as verified.
- Check progression gates, softlocks, power curves, encounter length, economy throughput, drop variance, pity rules and edge cases.
- Use deterministic seeds and reproducible scenarios where possible.
- Distinguish static arithmetic, simulation, paper combat, playtest and production evidence.

### 4.3 Narrative N0–N3
Build the story bible before writing bulk dialogue:
- **N0 Concept**: theme, dramatic question, world tone, player fantasy and narrative pillars.
- **N1 Architecture**: world rules/history, protagonist arc, antagonist's independent plan and motivation, faction conflict, chapter causality, character arcs, foreshadowing/payoff and ending-state graph.
- **N2 Playable script**: scene-by-scene scripts, quest chains, NPC dialogue pools, branching choices, flags, triggers and consequences.
- **N3 Production QA**: complete bilingual strings, continuity audit, voice audit, skip/readability test, native-language review, VO timing and in-game verification.

For every chapter record entry state, objective, opposition, turn, cost, new information, irreversible state change and exit hook. Adjacent chapters must be causally connected; "defeat boss → unlock map" alone is not a complete chapter arc.

Every important character needs desire, need, fear, secret, contradiction, voice profile, relationship changes and arc endpoint. Every antagonist needs a comprehensible objective, evidence, methods, cost and a plan that exists even if the protagonist does not.

Every quest needs prerequisites, trigger, objective contract, clue/guidance tier, narrative contribution, character/world-state change, failure/miss state, reward and connection to the main story. Distinguish mandatory contract information from exploratory clues.

Do not mislabel outlines, scene samples or partial dialogue as a complete script. Report coverage by main story, side quests, NPC pools, Chinese final text, English adaptation and VO readiness.

### 4.4 Dialogue craft
A line must serve at least one purpose: character, action, information, emotion or rhythm. Define each speaker's address terms, sentence length, vocabulary, taboo subjects, knowledge boundary and physical habits. Run:
- read-aloud test;
- anonymized speaker-identification test;
- function test;
- skip test;
- continuity/misplacement test.

Avoid exposition delivered by characters who have no reason to say it. A line must not reveal facts the speaker cannot know at that story state.

### 4.5 NPC, species and creature identity
Before batch generation, define species/body plans, ecology, culture, work logic and visual families. Then design individual characters with:
- body plan, height/build/proportions, silhouette, anatomy, facial materials and appendages;
- species, culture, profession, faction and personality as related but non-identical dimensions;
- clothing, tools, posture, locomotion, animation and voice;
- closest sibling and a comparison explaining why the character is recognizable.

Do not randomize trait lists into fake diversity. Do not equate species with morality, faction or profession. A group-shot silhouette test must distinguish key NPCs at normal gameplay scale.

Creatures/pets/enemies require habitat, activity pattern, social behavior, perception, movement, field behavior, combat AI, role, weaknesses, telegraphs, drops and capture/training boundaries.

### 4.6 Skills, items and equipment identity
A skill needs a distinct tactical decision: target geometry, timing, resource, risk/counterplay, synergy and visual/audio signature. Different names, elements or damage multipliers are not sufficient.

An item needs a distinct use case, mechanism channel, cost/limit, source/sink, replacement relationship, silhouette and feedback. Audit overlap across consumables, talismans, formations, artifacts, tools, materials and manuals. Merge or redesign exact duplicates unless they create a demonstrably different player decision.

## 5. Boss visual hierarchy

A Boss must be recognizable before the player reads its name or HP bar. Every Boss dossier defines:
- unique silhouette and at least two signature anatomical/structural features;
- projected scale/footprint or deliberate humanoid staging;
- material/detail hierarchy and palette tokens;
- idle motion, entrance, telegraph, cast, hit reaction, phase change and defeat motion;
- arena staging, audio signature, readability notes, asset budget and platform LOD.

Do not rely only on increased HP, damage, hue or a nearest-neighbor enlarged enemy sprite. In turn-based combat, telegraphs must communicate target geometry and turn boundary, not pretend the game has real-time dodge windows.

For 2.5D pseudo-pixel projects, retain the same logical pixel grid, camera projection, outline grammar and lighting rules. Use authored layered anatomy, palette-limited particles and low-resolution effects; avoid soft bloom, volumetric fog and high-frequency noise.

Review with appropriate recognition-time, black-silhouette, target-resolution thumbnail, telegraph-comprehension, audio-only and accessibility tests. Apply mobile-specific checks only when mobile is an approved target platform.

## 6. World-visible equipment and combat VFX

Apply this module only when the project includes mounts, transport items or visible battle equipment; otherwise omit it. The authoritative equipment state drives the world presentation; the visual layer never writes back to combat or inventory state.

When the project includes mounts or transport equipment, define mutually exclusive traversal modes and their ownership rules. Switching a mount or transport item must visibly replace the ridden model. A speed-only transport item:
- changes movement speed on already walkable routes only;
- has no map unlock, traversal tags, terrain bypass, combat effect, detection, hazard immunity or secondary power;
- uses a distinct ID/category/model from a battle-slot artifact with the same name.

When the project includes visible battle equipment, every equipped item must remain identifiable in field and battle scenes. A default high-slot layout may use full models in an inner orbit and identifiable miniature projections in an outer orbit. Adapt spacing, depth and scale to equipped count; do not hide identities at the smallest approved target resolution.

Combat logic resolves first and emits a confirmed trigger event. Only then may the artifact play:
`idle_orbit → readiness_pulse → orbit_break → windup → travel/area_motion → impact → return_to_orbit`.

Animation must never determine trigger conditions, targets, RNG, damage, cooldown or turn order. Passive artifacts play passive-specific feedback rather than fake active attacks.

If the project uses equipment rarity and creature progression auras, keep them as separate channels:
- Artifact aura follows item grade; color is accompanied by shape/motion/cadence.
- If the project defines progression-based creature auras, derive them from the creature's authoritative progression state and keep them distinct from item rarity effects.
- Aura is cosmetic/readability feedback unless a separate gameplay effect is explicitly designed.
- All approved target platforms preserve item identity and gameplay logic; platform-specific presentation may scale resource use without changing gameplay. Offer reduced-motion and reduced-flash settings.

## 7. Regional event lifecycle

Apply this module only when the project includes recurring regional disasters or comparable world events. A recurring regional disaster is a world-state system. Define:
- `READY → ACTIVE → COOLDOWN → READY`;
- a terminal `RESOLVED` state reached when the designated final Boss is defeated;
- timer basis (active gameplay, simulation/world time or wall-clock), pause states, per-region scope and save semantics;
- event seed, cycle index, active cells, warning cells, remaining time and resolution flag;
- safe-route/spawn exclusions and multi-channel telegraph.

When the region's final Boss is first defeated, transition to `RESOLVED` from **any** state, immediately clear active hazard/warning cells, stop damage, cancel cooldown and prohibit future cycles. This also applies if the event has never spawned. Save and restore the resolved state. Do not confuse recurring disaster removal with removal of normal weather or ordinary encounters.

If the user permits tuning, explain the expected change and label proposed durations/damage/density `[PH]` until playtested.

## 8. Localization and English quality

Use stable string keys and a single glossary. Keep content names separate from dialogue strings where their lifecycle differs. English must be authored for natural voice and cultural readability, not mechanically translated from Chinese.

For every language:
- preserve facts, choices, consequences, speaker intent and knowledge boundaries;
- lock one canonical term per concept;
- verify placeholders and key parity;
- audit UI length expansion, punctuation, speaker register and sentence rhythm;
- run dialogue read-aloud and native-language review.

A machine check cannot certify native fluency.

## 9. Research and open-source distillation

Research relevant high-quality repositories, tools and documented production methods. Verify current repository state, license, activity and relevance. Record:
- what design/architecture pattern can be learned;
- what cannot be copied (code, assets, names, stories, data);
- license/attribution risks;
- evidence date and confidence.

Stars are only a discovery signal, not proof of quality. Do not import unlicensed code or proprietary game assets. Distill patterns, not protected expression.

## 10. Validation and delivery

Run the applicable checks:
1. source/version and canonical-file audit;
2. design invariants and schema validation;
3. content identity and cross-category overlap;
4. narrative continuity, flags, quest graph and dialogue/voice audit;
5. localization key/placeholder/length audit;
6. numeric model/simulation;
7. Boss visual, equipment manifestation and world-event lifecycle audits;
8. human review, visual blind tests, paper combat and playtests as appropriate;
9. final build/manifest/checksum and delivery inventory.

Report evidence levels separately:
- schema/structure;
- design review;
- visual concept review;
- paper simulation;
- human playtest;
- in-engine integration and platform performance.

Every delivery lists what is complete, proposed, unverified, blocked and explicitly out of scope. Do not claim implementation or playtest if only documents/schema were produced.

## 11. Reference modules

The full distribution includes detailed methods, schemas, templates and scripts. The v5.5.0 release contains:
- `references/43-boss-visual-hierarchy.md`
- `references/44-equipment-manifestation-and-combat-vfx.md`
- `references/45-world-event-lifecycle-and-boss-resolution.md`
- `references/46-enemy-combat-identity-and-ai.md`
- `references/47-boss-encounter-and-hunt-knowledge.md`
- `references/48-regional-mythic-companion-and-mutation.md`
- `references/49-narrative-story-quest-production.md`
- `references/50-dialogue-voice-and-localization-qa.md`
- `references/51-world-state-and-regional-recovery.md`
- `references/52-open-source-reference-distillation.md`
- `references/53-adaptive-music-and-audio-state-machine.md`
- `references/54-pstack-engineering-verification-distillation.md`
- `references/55-pstack-task-routing-and-agent-workflows.md`
- `references/56-technology-neutral-project-architecture.md`
- `references/57-scope-and-ai-deliverability-management.md`
- `references/schemas/project-technology-profile.schema.json`
- `references/schemas/scope-baseline.schema.json`
- `references/schemas/` and `references/templates/`
- five audit scripts and their unit tests.

See the repository README and release manifest for the distribution inventory.


## 12. v5.6.0 production contracts

When the project includes combat-capable enemies, use reference 46 to separate species/ontology/relationship/encounter role and to specify readable AI policies. Do not let “beast”, “monster”, “spirit beast”, “pet” and “enemy” collapse into one taxonomy.

When designing Bosses, use references 43 and 47 together: the former governs visual hierarchy and readability; the latter governs signature mechanics, phases, hunt knowledge, clue fairness and Boss coverage. A Boss may be a beast, cultivator, NPC, construct, artifact, formation, spirit, disaster core or another explicitly defined origin. Count unique Boss entities separately from encounter instances.

When a project explicitly includes region-exclusive collectible companions, use reference 48. Only regions included in the approved scope baseline require a regional-exclusive rare companion. Regional identity/rarity and mutation are independent axes when both systems exist. Do not turn an optional content pattern into a universal requirement.

For narrative production, use references 49 and 50 with the N0–N3 workflow. Build one Story Bible and continuity ledger, expand each chapter into a causal playable beat sequence, connect story quests through a Quest Graph, and keep economy/mechanic tasks separate from character/world stories. A chapter outline or one cinematic scene per region is not a complete playable chapter. Dialogue requires speaker-voice, knowledge, read-aloud, skip, branch-echo and localization checks.

For regional events, combine references 45 and 51. A designated region-final Boss permanently resolves its event in every prior event state, and the result propagates to save data, hazards, timers, routes, NPC dialogue, quests and environmental presentation. Keep normal climate/ecology separate. When a project declares multiple regional events, audit every declared event individually rather than assuming one shared configuration proves coverage.

For research, use reference 52. Repository stars are a discovery signal only. Verify current activity, license and compatibility; distinguish adopt/adapt/distill/study-only/reject. Unlicensed decompilation projects remain study-only and never provide copied source, assets, maps, story or dialogue.

## 13. v5.6.0 validation commands

Run from the repository root:

```bash
python -m compileall -q scripts
python -m unittest discover -s scripts/tests -v
python scripts/presentation_audit.py --input examples/presentation/lingyou-presentation.sample.json
python scripts/content_coverage_audit.py --input examples/coverage/coverage.sample.json
python scripts/narrative_audit.py --input examples/narrative/narrative-qa.sample.json
python scripts/adaptive_music_audit.py --input examples/audio/adaptive-music.sample.json
python scripts/project_profile_audit.py --kind technology --input examples/technology/technology-profile.sample.json
python scripts/project_profile_audit.py --kind scope --input examples/scope/scope-baseline.sample.json
```

A passing structural audit is not evidence of narrative quality, visual recognition, fair Boss mechanics, balance, natural dialogue, native-language quality or fun. Those require human review and playtesting.


## 14. Adaptive music and encounter audio

Use reference 53 only when a project includes adaptive or event-driven music. A single music director owns music state and priority; scenes emit events rather than independently starting/stopping tracks. Define event-specific musical identities and priority arbitration appropriate to the project's actual encounter types. Specify transitions, loop points, stems, ducking, save/load, pause/resume, audio accessibility, target-platform budgets and asset rights.

Run the adaptive-music manifest audit. A structural pass cannot prove that music feels tense, wondrous or emotionally effective: listen to actual runtime output and review transitions on representative PC/mobile targets.

## 15. PStack-inspired engineering verification

Use references 54 and 55 when work crosses into implementation, automation, repository maintenance or evidence-based QA. Verify the real artifact and observable behavior, not only schema validity, import success, compilation or agent self-report. Select the appropriate proof level for the actual deliverable and target environment. Apply statecharts only to high-risk stateful behavior; sequence work into independently verifiable units; test public behavior; and explain measured numbers with method, sample and limitations.

GDD Forge remains the design/content authority. The implementation workflow for the user's selected technology owns runtime proof. Use only capabilities actually available in the current agent harness. Do not claim formal correctness from a bounded model or a green test suite.


## 16. Technology-neutral project architecture

GDD Forge is engine-, language-, framework-, vendor- and platform-neutral by default. Use reference 56 to separate game-design requirements from implementation choices. Maintain a project technology profile with one of: undecided, proposed, approved or locked. Respect a user-approved existing stack; when no stack is selected, compare plausible candidates against the project's actual requirements and explain tradeoffs. Never hardcode one engine or language as the default.

Keep core GDD content in technology-independent terms: behavior, state, data ownership, inputs/outputs, invariants, content schemas and acceptance criteria. Load a technology adapter only after the project stack is selected or when the user explicitly requests a technical comparison. Adapters are optional, version-scoped and independently maintained. Do not import adapter assumptions into the core skill.

## 17. Scope and AI deliverability gate

Use reference 57 before large-scale content generation, major feature additions, production planning or scope-changing revisions. Create a project-specific scope baseline; there are no universal limits for maps, creatures, quests, characters, bosses, systems or asset counts. Inventory what exists, identify duplicates, and test reuse/merge/defer/remove options before adding net-new scope.

Evaluate player value, uniqueness, reuse potential, implementation effort, dependency/blast radius, content-production cost, context/documentation load and verification cost. Use scores as transparent decision aids, not automatic truth. Assign P0–P3 priority and phase work into independently verifiable slices. Every scope increase records its reason, expected player value, cost, affected dependencies, verification impact and any offsetting reduction. If no reduction is appropriate, explain why the increase is worth it. Do not silently expand scope or convert an illustrative target into a hard cap.

Estimate AI deliverability from the actual task boundaries, available tools, artifact size, dependency graph, context requirements and testability. Prefer one authoritative source, selective reference loading and generated views over duplicated documents. A smaller, complete and polished experience is preferable to a larger unfinished one when the extra scope does not create proportional player value.

## 18. PStack-derived task routing

For non-trivial work, classify the task and load only the relevant workflow from reference 55. Typical routes include investigation, design/architecture, feature, bug/root-cause, refactor, prototype, performance/measurement, adversarial review, skill authoring/evaluation, multi-phase execution and release verification. Do not run every workflow for every task.

Frame the smallest useful change and a falsifiable definition of done. Ground it in the authoritative sources. Name the data/state model before implementation. Choose sequential slices, parallel workers or competing prototypes based on task structure and available harness capabilities. Give parallel workers isolated writable areas and explicit contracts. If parallel execution is unavailable or unsafe, work sequentially. Verify each slice before advancing, then independently inspect the final artifact and report evidence, uncertainty and blockers.

Use PStack principles as decision rules, not as names to recite. Never copy Cursor-specific commands, model names, subagent types, plugins, path conventions or merge tools into the core workflow. Map the underlying capability to the current agent harness; if unavailable, use a safe sequential fallback.