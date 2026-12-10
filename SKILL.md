---
name: gdd-forge
description: "Create, revise and audit production-ready game design documents and content specifications. Covers game systems, balance, narrative N0-N3, quests/dialogue, NPC/species anatomy, pets/enemies/Bosses, skill/item differentiation, world-visible equipment, combat VFX, regional events, bilingual localization, source governance, adaptive music and evidence-based engineering verification. Design/documentation only by default; does not implement the game."
license: MIT
version: 5.5.0
---

# GDD Forge v5.5.0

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

Ask at most one blocking question per turn. Reuse known context rather than making the user repeat it.

## 3. Choose the right documentation profile

- **Concept**: core fantasy, fun hypothesis, pillars, audience, risk list and decision ledger.
- **Prototype**: compact GDD, core-loop/system cards, paper prototype and test hypotheses.
- **Vertical slice**: GDD, slice content pack, critical implementation contracts, narrative sample and acceptance tests.
- **Production**: GDD, Content Bible, implementation spec, narrative bible, entry/handoff card, schemas, validation reports and change ledger.

Do not force a four-book production pack on a small prototype. Do not downgrade a large project when the user asks for a complete design.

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

Review with 1.5-second recognition, black-silhouette, mobile-thumbnail, telegraph comprehension, audio-only and accessibility tests.

## 6. World-visible equipment and combat VFX

The authoritative equipment state drives the world presentation; the visual layer never writes back to combat or inventory state.

Traversal modes are mutually exclusive:
- `FOOT`
- `MOUNT`
- `TRANSPORT_ARTIFACT`

Switching a mount or transport item must visibly replace the ridden model. A speed-only transport artifact:
- changes movement speed on already walkable routes only;
- has no map unlock, traversal tags, terrain bypass, combat effect, detection, hazard immunity or secondary power;
- uses a distinct ID/category/model from a battle-slot artifact with the same name.

Every equipped battle artifact must remain identifiable in field and battle scenes. A default high-slot layout may use full models in an inner orbit and identifiable miniature projections in an outer orbit. Adapt spacing, depth and scale to equipped count; do not hide identities on mobile.

Combat logic resolves first and emits a confirmed trigger event. Only then may the artifact play:
`idle_orbit → readiness_pulse → orbit_break → windup → travel/area_motion → impact → return_to_orbit`.

Animation must never determine trigger conditions, targets, RNG, damage, cooldown or turn order. Passive artifacts play passive-specific feedback rather than fake active attacks.

Artifact rarity aura and pet realm aura are separate channels:
- Artifact aura follows item grade; color is accompanied by shape/motion/cadence.
- A pet at Nascent Soul realm or above receives a gold realm aura derived from the pet's own realm, wrapping its body.
- Aura is cosmetic/readability feedback unless a separate gameplay effect is explicitly designed.
- PC and mobile preserve item identity and logic; mobile may reduce particle count/update rate. Offer reduced-motion and reduced-flash settings.

## 7. Regional event lifecycle

A recurring regional disaster is a world-state system. Define:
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
- `references/schemas/` and `references/templates/`
- four audit scripts and their unit tests.

See the repository README and release manifest for the distribution inventory.


## 12. v5.5.0 production contracts

When the project includes combat-capable enemies, use reference 46 to separate species/ontology/relationship/encounter role and to specify readable AI policies. Do not let “beast”, “monster”, “spirit beast”, “pet” and “enemy” collapse into one taxonomy.

When designing Bosses, use references 43 and 47 together: the former governs visual hierarchy and readability; the latter governs signature mechanics, phases, hunt knowledge, clue fairness and Boss coverage. A Boss may be a beast, cultivator, NPC, construct, artifact, formation, spirit, disaster core or another explicitly defined origin. Count unique Boss entities separately from encounter instances.

When a project has regional companion collection, use reference 48. Every required region receives at least one region-exclusive ultra-rare companion with premium visual, growth, stat and signature-skill identity. Regional mythic identity and mutation are independent persisted axes. Do not substitute a mutation skin for a regional mythic design.

For narrative production, use references 49 and 50 with the N0–N3 workflow. Build one Story Bible and continuity ledger, expand each chapter into a causal playable beat sequence, connect story quests through a Quest Graph, and keep economy/mechanic tasks separate from character/world stories. A chapter outline or one cinematic scene per region is not a complete playable chapter. Dialogue requires speaker-voice, knowledge, read-aloud, skip, branch-echo and localization checks.

For regional events, combine references 45 and 51. A designated region-final Boss permanently resolves its event in every prior event state, and the result propagates to save data, hazards, timers, routes, NPC dialogue, quests and environmental presentation. Keep normal climate/ecology separate. When a project declares seven regional disasters, audit all seven individually rather than assuming one shared configuration proves coverage.

For research, use reference 52. Repository stars are a discovery signal only. Verify current activity, license and compatibility; distinguish adopt/adapt/distill/study-only/reject. Unlicensed decompilation projects remain study-only and never provide copied source, assets, maps, story or dialogue.

## 13. v5.5.0 validation commands

Run from the repository root:

```bash
python -m compileall -q scripts
python -m unittest discover -s scripts/tests -v
python scripts/presentation_audit.py --input examples/presentation/lingyou-presentation.sample.json
python scripts/content_coverage_audit.py --input examples/coverage/coverage.sample.json
python scripts/narrative_audit.py --input examples/narrative/narrative-qa.sample.json
python scripts/adaptive_music_audit.py --input examples/audio/adaptive-music.sample.json
```

A passing structural audit is not evidence of narrative quality, visual recognition, fair Boss mechanics, balance, natural dialogue, native-language quality or fun. Those require human review and playtesting.


## 14. Adaptive music and encounter audio

Use reference 53 whenever a project has Bosses, rare/collectible companions, dynamic world events or scripted encounter music. A single music director owns music state and priority; scenes emit events rather than independently starting/stopping tracks. Boss intro/combat/phase/victory and regional-mythic discovery/reveal/encounter must have distinct emotional identities. Active Boss combat outranks a lower-priority mythic discovery cue; defer the latter and revalidate the world state before resuming. Specify transitions, loop points, stems, ducking, save/load, pause/resume, audio accessibility, PC/mobile budgets and asset rights.

Run the adaptive-music manifest audit. A structural pass cannot prove that music feels tense, wondrous or emotionally effective: listen to actual runtime output and review transitions on representative PC/mobile targets.

## 15. PStack-inspired engineering verification

Use reference 54 to translate the PStack Prove It Works principle and selected engineering methods into the project's implementation handoff. Verify the real exported/running game and observable behavior, not only schema validity, successful import, compilation or an agent's self-report. Prefer deterministic, repeatable checks and visible evidence. Apply statecharts to complex combat, pet, disaster, quest and music lifecycles; sequence large content/implementation sweeps into small verifiable units; test player-visible behavior; and benchmark actual target devices.

PStack is complementary to GDD Forge, not a replacement. GDD Forge remains the design/content authority; the Godot implementation workflow owns runtime proof. Adopt only the relevant PStack skills after checking the local Codex adapter and tool capabilities. Do not claim formal correctness from a bounded model or a green test suite.
