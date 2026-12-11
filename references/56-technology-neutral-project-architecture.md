# 56 · Technology-Neutral Project Architecture

## 1. Purpose

The GDD Forge core describes the game and its required behavior without assuming an engine, programming language, framework, editor, vendor or deployment platform. Technology is a project decision, not a hidden default.

## 2. Three layers

1. **Technology-neutral design core:** player experience, mechanics, domain entities, state/lifecycle, rules, data contracts, content, narrative, economy, accessibility and acceptance criteria.
2. **Optional technology adapters:** engine/framework/language/platform-specific mappings, toolchains, implementation patterns, build steps and verification methods.
3. **Project technology profile:** the user's actual requirements, selected stack, versions, target platforms, constraints, decision status and rationale.

Do not mix adapter-specific code or assumptions into the core GDD. Load only adapters relevant to the approved project profile.

## 3. Technology decision lifecycle

Use one explicit status:
- **undecided:** requirements are known but no stack is selected;
- **proposed:** one or more candidates are recommended but not approved;
- **approved:** the user has accepted a candidate for the project;
- **locked:** the selected stack is treated as a controlled project constraint; changing it requires an impact review.

A previously user-selected stack is authoritative. Do not reopen the choice unless the user asks, the stack becomes infeasible, or new evidence reveals a material blocker.

When the stack is undecided, first derive requirements:
- game genre and interaction model;
- visual/rendering needs and content pipeline;
- target platforms, input methods and performance envelope;
- online/offline, networking, persistence and modding requirements;
- accessibility and localization;
- team skills, AI coding-agent capabilities and available tooling;
- licensing, budget, build/release and maintenance constraints.

Compare plausible candidates using criteria that matter to this project. Explain fit, risks, tradeoffs, version compatibility, integration cost and evidence quality. Do not recommend a stack solely because it is popular or familiar. For a high-impact uncertain decision, prototype the riskiest unknown before locking the choice.

## 4. Adapter contract

Every optional adapter should declare:
- technology name and supported version range;
- compatible target platforms;
- required tools, plugins and external services;
- project capabilities it supports and known limitations;
- mappings from neutral domain/data contracts to implementation structures;
- validation/build/runtime commands, where available;
- evidence date, source links, license and maintenance status.

An adapter must not redefine the game's canon or change a player-facing rule for implementation convenience. If a platform cannot support a requirement, report the gap and alternatives rather than silently weakening the design.

## 5. Neutral contracts

Prefer behavior-oriented statements:
- “The interaction enters state X when condition Y is satisfied.”
- “The save record preserves fields A, B and C across application restart.”
- “The player receives feedback within the specified response window.”
- “The feature must pass the acceptance scenario on each declared target platform.”

Avoid engine-shaped statements in the core:
- naming a scene/node/component class as if universal;
- requiring a specific scripting language or project folder layout;
- treating one engine's export pipeline as the default;
- using one editor/plugin's workflow as a universal rule.

Implementation examples may be included only inside a clearly labelled optional adapter or a user-selected project profile.

## 6. AI deliverability

Technology fit includes more than theoretical engine capability. Assess whether the actual coding agent can inspect, edit, run and verify the chosen project. Check tool availability, repository access, build environment, debugging and test automation. A theoretically suitable stack can still be a poor choice if the current development workflow cannot prove changes reliably.

Do not promise implementation capability from the engine name alone. State what can be authored, what can be built, what can be run and what can be tested in the available environment.

