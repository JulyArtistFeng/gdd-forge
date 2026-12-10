# GDD Forge v5.3.0 — Evidence-Driven Game Design & Content QA Skill

GDD Forge helps designers create, maintain, audit and deliver game-design documentation. It is a **design/documentation/content-specification Skill**, not a game implementation agent.

## What's new in v5.3.0

- Adaptive documentation profiles: concept, prototype, vertical slice and production; avoids imposing a four-book pack on small projects.
- Source-of-truth inventory and change-impact graph for existing projects; prevents stale copies and silent conflict resolution.
- Stronger NPC/character audits with legacy roster aliases, repeated voice/prop/costume warnings and full-signature collision checks.
- Stronger cross-category content audits for skills, creatures, materials, consumables, talismans, formations, artifacts, tools and manuals.
- Content identity graph: nearest siblings, cross-category overlap, sources/sinks, unlocks, visual families and coverage by category.
- Human evidence levels D0–D5 for schema, design, visual, model, playtest and production integration; machine PASS never claims fun or readability.
- New references 39–45 for lineage/anatomy, skill/item distinction, existing-project revision, boss visual hierarchy, equipment manifestation and world-event lifecycle.
- Identity audits now block unknown content kinds and detect exact effect overlaps across categories; character schema includes body plan, proportions and appendages.
- Boss visual hierarchy: recognizable silhouettes, signature anatomy, scale/staging, telegraphs, phase changes and audio cues.
- World-visible equipment: mount/transport switching, active/passive artifact orbit layers, automatic cast motion and grade-based aura.
- Pet Nascent Soul aura is tracked separately from artifact rarity aura; region disasters can enter a permanent `RESOLVED` state after the final boss.
- Added presentation manifest schema, templates, example and automated audit.
- Design-only scope is explicit: no game code, engine scenes or playable builds unless separately requested.

## Core capabilities

- Four-book production documentation system when project scale warrants it.
- Narrative N0–N3, story bible, chapter arcs, quest graphs, continuity ledger and dialogue craft.
- Character/species/body-plan/culture/faction design, including silhouette and group-shot tests.
- Creature/pet/enemy/Boss ecology, skills/abilities, itemization and cross-category redundancy review.
- Balance/economy, art/audio pipelines, localization, repository research, source/license review and validation tooling.

## Principles

1. Preserve confirmed decisions; label proposals, assumptions, placeholders and open questions.
2. Inspect source files before editing; one authoritative source per fact.
3. A different name, color, species tag, rarity or coefficient is not meaningful differentiation.
4. NPCs must have coherent anatomy, culture, work logic, silhouette, motion and voice—not random trait combinations.
5. Skills and items must create distinct player decisions and survive nearest-sibling comparison.
6. Automated audits are triage, not human approval.
7. Report coverage per category; do not hide incomplete categories in a grand total.
8. The Skill improves design documents; it does not silently implement the game.

## Repository layout

```text
gdd-forge/
├── SKILL.md
├── README.md
├── references/      # methods, research, templates and schemas
├── scripts/         # builders, validators, audits and tests
├── examples/        # generic, non-user-specific examples
└── .github/         # quality checks
```

## Quick start

```bash
python3 -m compileall -q scripts
python3 -m unittest discover -s scripts/tests -v
python3 scripts/self_test.py
python3 scripts/character_audit.py --input examples/identity/characters.sample.json
python3 scripts/content_identity_audit.py --skills examples/identity/skills.sample.json --items examples/identity/items.sample.json
```

For a new project, read `SKILL.md`, choose a documentation profile, and run `scripts/init_project.py`. For an existing project, start with source inventory and current decisions; do not regenerate the whole document set unless requested.

## Research and licenses

Research inputs and distilled takeaways are recorded in `RESEARCH_NOTES.md` and `references/22-reference-repos.md`. No third-party code, game assets, character names, stories, proprietary datasets or source text are bundled. Each referenced repository retains its own license.

## Version

- **5.3.0** — boss visual hierarchy, world-visible equipment manifestation, combat VFX/aura separation, regional disaster resolution and presentation audits.
- **5.2.0** — lineage/anatomy and individual variation, skill/item channel separation, existing-project revision workflow, cross-category audit hardening.
- **5.1.0** — adaptive doc profiles, source-of-truth/change-impact workflow, content identity graph, expanded audits and evidence-level human QA.
- **5.0.0** — character/species, creature, skill, item and content identity system.
- **4.0.0** — narrative N0–N3 and production QA.

License: MIT. See `LICENSE`.
