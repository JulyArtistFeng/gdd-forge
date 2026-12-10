# GDD Forge v5.6.0 — Evidence-Driven Game Design & Production QA

GDD Forge turns game-design intent into traceable design documents, content specifications, schemas, audits and production handoffs. It is a **design/documentation/QA Skill**, not a game implementation agent.

- Repository: https://github.com/JulyArtistFeng/gdd-forge
- Skill entry: `SKILL.md`
- License: MIT
- Release branch: `release/v5.6.0`

## What's new in v5.6.0

- Enemy taxonomy and combat-AI identity: separate species, ontology, social status, player relationship and encounter role; define readable AI state policies and tactical signatures.
- Mechanic-driven Boss hunts: Bosses are not restricted to beasts; add phase/mechanic/clue/counterplay dossiers and a persistent hunt-knowledge progression.
- Boss coverage integrity: every secret realm references a designed Boss profile even when a run can avoid it; distinguish unique Boss entities from encounter instances.
- Regional mythic companions: every required region gets an exclusive ultra-rare companion with a premium silhouette, model, growth curve, stats and signature skill.
- Mutation is an independent axis from regional rarity/identity; both persist and can coexist.
- Narrative production QA: Story Bible, chapter beat contracts, Quest Graph, continuity ledger, branch consequences and N0–N3 completion reporting.
- Dialogue craft and localization QA: five-pass editing, speaker-blind tests, knowledge boundaries, native review and read-aloud gates.
- Regional recovery integration: final-Boss victory propagates to disaster state, hazards, timers, NPCs, quests, routes, save data and world presentation.
- Added content-coverage and narrative audit scripts, JSON schemas, templates, examples, unit tests and a GitHub Actions quality workflow.
- Adaptive Music System separates Boss intro/combat/phase/victory music from regional-mythic discovery/reveal/encounter music, with priority arbitration, deferred cues, save/load, accessibility and PC/mobile budgets.
- PStack distilled beyond Prove It Works: 24 engineering principles, task/playbook routing, architecture-first design, selective parallelism, adversarial review, TDD where practical, skill evaluation, context control and evidence-based delivery.
- Technology-neutral core with optional engine/platform adapters and an explicit user-approved project technology profile.
- Scope & AI Deliverability Management: project-specific content budgets, reuse-before-add, dependency/test-surface analysis, P0–P3 priorities, phase gates and auditable scope changes.
- Technology-profile and scope-baseline schemas, starter examples, audits and unit tests.
- Research ledger snapshots candidate repositories and license boundaries; no third-party code, game assets, maps, stories, dialogue or music are bundled.

## Core capabilities

- Technology-neutral design core, optional technology adapters and project technology-profile audits.
- Project scope baselines, content budgets, reuse/merge/defer decisions and AI deliverability reviews.

- Adaptive documentation profiles: concept, prototype, vertical slice and production.
- System design, balance hypotheses, economy sources/sinks, progression and encounter modelling.
- Narrative N0–N3: world canon, character arcs, antagonist agency, chapter causality, quest graphs, playable scenes and continuity.
- Character/species/body-plan/culture/faction design, NPC voice and group-silhouette audits.
- Creature/pet/enemy/Boss ecology, AI, capture/recruit rules, Boss hunt mechanics and regional mythic companion design.
- Skills/items/equipment identity, cross-category overlap checks and progression differentiation.
- World-visible equipment, mount/transport switching, artifact orbit/VFX, rarity aura and pet realm aura.
- Regional disaster lifecycle and permanent Boss-based resolution.
- Bilingual localization, source governance, GitHub research and evidence-level QA.
- Adaptive music for Bosses, regional-mythic companions and world events.
- Evidence-based handoff from GDD to the user's selected implementation stack; structural checks remain separate from runtime and device proof.

## Repository layout

```text
gdd-forge/
├── SKILL.md
├── README.md
├── CHANGELOG.md
├── LICENSE
├── references/
│   ├── 43-boss-visual-hierarchy.md
│   ├── 44-equipment-manifestation-and-combat-vfx.md
│   ├── 45-world-event-lifecycle-and-boss-resolution.md
│   ├── 46-enemy-combat-identity-and-ai.md
│   ├── 47-boss-encounter-and-hunt-knowledge.md
│   ├── 48-regional-mythic-companion-and-mutation.md
│   ├── 49-narrative-story-quest-production.md
│   ├── 50-dialogue-voice-and-localization-qa.md
│   ├── 51-world-state-and-regional-recovery.md
│   ├── 52-open-source-reference-distillation.md
│   ├── 53-adaptive-music-and-audio-state-machine.md
│   ├── 54-pstack-engineering-verification-distillation.md
│   ├── 55-pstack-task-routing-and-agent-workflows.md
│   ├── 56-technology-neutral-project-architecture.md
│   ├── 57-scope-and-ai-deliverability-management.md
│   ├── schemas/
│   └── templates/
├── scripts/
│   ├── presentation_audit.py
│   ├── content_coverage_audit.py
│   ├── narrative_audit.py
│   ├── adaptive_music_audit.py
│   ├── project_profile_audit.py
│   └── tests/
├── examples/
│   ├── presentation/
│   ├── coverage/
│   ├── narrative/
│   ├── audio/
│   ├── technology/
│   └── scope/
└── .github/workflows/quality.yml
```

## Quick start

Read `SKILL.md` first. For an existing project, inventory the canonical sources and current decisions before editing. Preserve confirmed canon; label proposals and untested values `[PH]`.

Run the dependency-free validation suite with Python 3.12+:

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

## Reference projects and license policy

The current research snapshot is in `references/52-open-source-reference-distillation.md`. It includes Dialogic, Ink, Godot Dialogue Manager, Yarn Spinner, Inky, MengTo/Skills, Boss Fight Atlas, selected Pokémon decompilation projects and PStack. PStack is an engineering workflow reference, not a game-design authority. GDD Forge distills its principles and task-routing patterns into references 54–55 without copying harness-specific commands or model settings.

Stars are only a discovery signal. Check current license, maintenance, compatibility with the user's selected stack and integration cost before adopting a dependency. Projects without an explicit license, including the referenced decompilation repositories in the snapshot, are study-only. Do not copy code, assets, ROM resources, maps, characters, stories, dialogue, music or proprietary data.

## Evidence levels and limitations

Automated audits verify structure, required fields, references and selected invariants. They do **not** certify:
- that the game is fun or balanced;
- that a Boss is fair, memorable or visually readable;
- that characters sound distinct in actual play;
- that a plot is emotionally effective or coherent to players;
- that English is native-quality;
- that adaptive music creates the intended emotion or transitions sound natural;
- that performance and usability are acceptable on every declared target platform;

Those claims require appropriate human review, paper simulation, playtesting, localization review and in-engine device testing. Every delivery must distinguish what is complete, proposed, unverified, blocked and out of scope.
