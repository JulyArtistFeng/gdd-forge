# 52 · Open-Source Research & Distillation Ledger

**Snapshot date:** 2026-12-11. Stars, maintenance and licenses can change; re-check before adopting a dependency.

## Decision rule

Stars are a discovery signal, not proof of fit. For every candidate, verify repository, current activity, release compatibility, actual license file, dependencies, security and integration cost. Classify it as `ADOPT`, `ADAPT`, `DISTILL`, `STUDY_ONLY` or `REJECT`. No-license or unclear-license projects are not assumed safe to copy.

## Narrative and dialogue

| Project | Snapshot | License | Useful pattern | Decision |
|---|---:|---|---|---|
| [dialogic-godot/dialogic](https://github.com/dialogic-godot/dialogic) | 6,218 stars | MIT | Godot dialogue, character/event integration and runtime workflow | DISTILL; evaluate plugin compatibility separately |
| [inkle/ink](https://github.com/inkle/ink) | 5,127 stars | MIT | State-driven interactive narrative, variables, branches and testable story flow | DISTILL; optional tool evaluation |
| [nathanhoad/godot_dialogue_manager](https://github.com/nathanhoad/godot_dialogue_manager) | 4,034 stars | MIT | Nonlinear dialogue structure and Godot integration | DISTILL; compare with Dialogic before choosing |
| [YarnSpinnerTool/YarnSpinner](https://github.com/YarnSpinnerTool/YarnSpinner) | 2,893 stars | MIT | Dialogue compiler/runtime separation and engine-agnostic content | DISTILL |
| [inkle/inky](https://github.com/inkle/inky) | 2,769 stars | No license identified in repository metadata snapshot | Interactive authoring, preview and branch replay | STUDY_ONLY until license is verified |

## Agent skills and design workflow

| Project | Snapshot | License | Useful pattern | Decision |
|---|---:|---|---|---|
| [MengTo/Skills](https://github.com/MengTo/Skills) | 9,979 stars | MIT | Modular skill packaging, tool-oriented workflows and reusable instructions | DISTILL; not a game-design authority |
| [LogicOber/Worldview-Skills](https://github.com/LogicOber/Worldview-Skills) | 2 stars | Apache-2.0 | Specialized game/fiction skill decomposition | DISTILL selectively |
| [xiaomi867/GameDesignSuite](https://github.com/xiaomi867/GameDesignSuite) | 0 stars | No license identified in metadata snapshot | System/combat/economy design skill organization | STUDY_ONLY until license review |

## Game architecture and Boss mechanics

| Project | Snapshot | License | Useful pattern | Decision |
|---|---:|---|---|---|
| [pret/pokeemerald](https://github.com/pret/pokeemerald) | 3,748 stars | No license identified in metadata snapshot | Data tables, event scripts, map/encounter separation and state transitions | STUDY_ONLY; decompilation, no source/assets/content copying |
| [pret/pokeheartgold](https://github.com/pret/pokeheartgold) | 779 stars | No license identified in metadata snapshot | Field-event and map progression architecture | STUDY_ONLY; no ROM-derived assets/content |
| [polyakovin/boss-fight-atlas](https://github.com/polyakovin/boss-fight-atlas) | 2 stars | MIT | Boss-mechanic vocabulary, phase/counterplay analysis and multilingual reference structure | DISTILL selectively; low stars, useful narrow fit |



## Engineering workflow and verification

| Project | Snapshot | License | Useful pattern | Decision |
|---|---:|---|---|---|
| [backnotprop/pstack](https://github.com/backnotprop/pstack) (standalone mirror of [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack), by Poteto) | repository snapshot 2026-12-11; upstream mirror tree 9fa04c93a927f6e2adf50803acd227bfb55d77af | MIT | Agent Skills for rigorous AI-assisted engineering: 24 principles, task playbooks, task routing, TDD, architecture, prototype comparison, parallel work, adversarial review, context management, skill evaluation and verification; standalone mirror documents cross-harness support including Codex | DISTILL selectively; not a game-design authority and not a substitute for project-specific runtime tests |

PStack is a workflow/skills collection, not a runtime test framework. The project adaptation is documented in reference 54. Re-check repository synchronization, license and the current agent-harness adapter before installing; use only the skills needed by the current workflow. GDD Forge distills general methods and does not depend on installing PStack.

## Distillation rules

1. Record the repository, path, evidence date, license and exact pattern being learned.
2. Explain how the pattern is redesigned for the user's genre, project constraints, selected technology and target platforms.
3. Never copy third-party source, art, sound, characters, maps, story, dialogue or proprietary data unless rights and license explicitly permit it.
4. A decompilation project without an explicit license is `STUDY_ONLY`; do not extract ROM assets or code for redistribution.
5. Do not install multiple dialogue frameworks just because they are popular. Select one only after checking compatibility with the user's chosen engine/framework version, localization, save/load, authoring workflow and declared target platforms.
6. Re-audit license, maintenance and compatibility before release. The snapshot is not a legal opinion.

