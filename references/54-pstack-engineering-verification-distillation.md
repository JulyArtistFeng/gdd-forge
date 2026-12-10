# 54 · PStack Engineering Workflow & Prove-It-Works Distillation

**Research snapshot:** 2026-12-11  
**Primary source:** [backnotprop/pstack](https://github.com/backnotprop/pstack), a standalone mirror of [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack), authored by Poteto and maintained as a mirror by backnotprop. Repository metadata identified MIT licensing at the snapshot date.

## 1. What it is—and what it is not

PStack is a collection of Agent Skills, engineering principles and task playbooks for AI-assisted software work. It is not a game-design authority, game engine, test framework or substitute for a project-specific architecture. Its `principle-prove-it-works` skill says to inspect the real artifact and observable behavior, not rely on self-report, file timestamps, cached output or a successful compile. It recommends making checks deterministic and repeatable where possible.

Distill the engineering discipline into GDD Forge and the project's implementation workflow. Do not copy PStack wholesale or claim its tools are automatically available in every agent/runtime.

## 2. Principles with high value for a Godot 4 PC/mobile RPG

| PStack concept | Project adaptation | Where it matters |
|---|---|---|
| Prove It Works | Verify the exported/running game and observable result, not just a passing build | Bosses, pets, BGM, saves, UI, mobile exports |
| Model the Domain | Use explicit registries, typed resources and state machines instead of scattered scene conditionals | Boss phases, pet rarity/mutation, music arbitration, disasters, quests |
| Sequence Verifiable Units | Deliver one bounded feature/region slice at a time; each ends with evidence | Vertical slice, region rollout, system migrations |
| Test Behavior, Not Implementation | Assert player-visible outcomes and invariants, not internal method names | Combat, capture, dialogue branches, traversal |
| Fix Root Causes | Reproduce the symptom and trace the first invalid state before adding guards | AI bugs, duplicate triggers, save corruption, audio races |
| Experience First | Prefer player comprehension, delight and fair feedback over implementation convenience | Boss tells, rare-pet reveal, UI/audio feedback |
| Build the Lever | Create reusable validators, generators and test harnesses for repetitive checks | Content manifests, skill/item audits, build verification |
| Explain the Number | State device, build, scene, sample, measurement method and limits for every performance claim | FPS, memory, load time, battery/thermal behavior |
| Statechart/formal verification | Model high-risk transition systems and check invariants/counterexamples | Disaster resolution, save/load, music priority and event overlap |

## 3. The project's proof ladder

A completed task should report which evidence exists; do not collapse these into one green check:

1. **Static/schema proof:** IDs, references, required fields, content coverage and forbidden combinations.
2. **Unit proof:** pure rules such as damage calculation, priority arbitration, drop probability and progression gates.
3. **Integration proof:** real Godot resources, scenes, signals, save data, audio buses and UI wiring load and interact correctly.
4. **Runtime proof:** launch the actual game/export and drive the feature in the real scene with deterministic seeds.
5. **Human experience proof:** a reviewer can understand the tell, distinguish the creature, hear the intended music transition and complete the loop.
6. **Target-device proof:** exported PC and representative mobile builds meet measured performance, memory, control and audio constraints.

A successful import, parse, compile or CI job is evidence for that step only. It does not prove the gameplay experience.

## 4. Concrete verification contracts for Lingyou-style systems

### Boss encounter
- Start the real encounter and capture the Boss's telegraph, target/area, phase transition and recovery window.
- Verify at least one intended counterplay changes the fight state or creates a punish window.
- Verify an incorrect response has the documented consequence without an undisclosed instant-kill rule.
- Repeat with deterministic seeds and at least two viable party/loadout plans.
- Record the observed result and the exact build/encounter ID.

### Regional-mythic companion
- Verify identity rarity and mutation are independent persisted fields.
- Test baseline mythic, mutated mythic and mutated ordinary companion as distinct combinations.
- Exercise the acquisition route, clue route, spawn conditions, capture/recruitment and save/load.
- Confirm the discovery/reveal theme plays and returns to the correct exploration theme.
- Do not infer a spawn-rate guarantee from one lucky run; use deterministic probability tests and a documented sample plan.

### Adaptive music
- Drive the actual Boss sequence: approach → intro → combat → phase → victory → exploration.
- Drive the mythic sequence: discovery → reveal → encounter → capture/recruitment → exploration.
- Trigger mythic discovery during Boss combat; verify Boss music keeps priority and the discovery cue is deferred or expires according to policy.
- Verify there is no stale callback, duplicate stream, abrupt silence, clipping or incorrect restore after pause, scene change and save/load.
- Inspect audio state programmatically, then listen to the actual output. Emotional fit cannot be certified by a property assertion.

### Regional disaster and save
- Test Boss victory from READY, ACTIVE and COOLDOWN; verify RESOLVED persists through save/load and re-entry.
- Verify timers, hazards, NPC dialogue, routes and quest flags agree with the same authoritative region state.
- Model-check only the high-risk transition invariants where concurrency/order makes ordinary tests insufficient.

### PC/mobile performance
- Record the actual export, hardware/device, OS, graphics settings, scene, duration and measurement method.
- Measure frame-time distribution, memory, loading, audio decode/streaming and thermal behavior; do not report FPS alone.
- Compare against a frozen baseline on the same device/settings. State sample size and uncertainty.

## 5. Recommended workflow for Codex/Godot

1. Read the canonical GDD, data schema and acceptance criteria before changing code.
2. Name the authoritative data shape and owner before adding logic.
3. For boundary-crossing changes, settle scene/resource ownership and signals before implementation.
4. Write the smallest behavior-level test or a runnable reproduction first.
5. Implement one verifiable slice, not a broad batch of speculative code.
6. Run static checks, unit tests, integration tests and the actual exported build as appropriate.
7. Try to falsify the success claim: test negative paths, invalid save states, duplicate triggers, stale callbacks, missing resources and event overlap.
8. Keep concise evidence visible: command, build/commit, device, expected result, observed result, screenshots/video/audio capture where useful.
9. Only then report PASS, PARTIAL, BLOCKED or NOT TESTED. Never call a proxy check a runtime proof.

## 6. Selective adoption, not blind installation

Useful PStack skills to evaluate for the Codex implementation workflow include `principle-prove-it-works`, `principle-model-the-domain`, `principle-sequence-verifiable-units`, `principle-test-behavior-not-implementation`, `principle-fix-root-causes`, `statechart`, `tdd`, `architect`, `benchmark-checklist` and `interrogate`. `poteto-mode` is the orchestration entry point, but some playbooks depend on agent/subagent capabilities and harness-specific adapters; verify the local Codex setup before relying on them.

GDD Forge remains the design/content authority. PStack-style engineering verification is the implementation/QA discipline. A project-specific Godot verification harness should connect the two with repeatable commands and acceptance manifests.

## 7. License and attribution boundary

The snapshot repository declares MIT. Re-check the source repository and license before installation or redistribution. Distill general engineering methods; do not copy proprietary source, game assets, dialogue, music or unrelated project content. Repository stars and popularity are discovery signals, not quality guarantees.
