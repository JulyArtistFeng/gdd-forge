# 57 · Scope and AI Deliverability Management

## 1. Purpose

Control project size without imposing universal content caps. The goal is not the smallest possible game; it is the smallest coherent scope that delivers the intended player experience at the required quality and can be produced, integrated and verified with the available resources.

Use this module before full production GDD generation, large content batches, major feature additions, roadmap changes or a scope increase.

## 2. Establish a project-specific baseline

Record:
- project stage and release target;
- target platforms and quality expectations;
- approved pillars, core loop and anti-pillars;
- existing content inventory and authoritative sources;
- budget dimensions relevant to the project (for example maps, unique character archetypes, creature species, boss encounters, quests, systems, bespoke assets, music or localization strings);
- current baseline, proposed target, unit, estimate confidence and reason for each budget dimension;
- known constraints: team/time, tool availability, asset pipeline, context, integration and QA capacity.

There are no universal correct counts for maps, creatures, bosses, quests, NPCs, systems, items, skills, assets or documents. A budget is a project-specific planning baseline, not a quota or an automatic deletion rule.

## 3. Reuse before add

For every proposed new item, ask in this order:
1. Does existing content already meet the player need?
2. Can a data/configuration change, variant, behavior package, procedural combination or presentation change deliver the distinction?
3. Can two overlapping items be merged without losing a meaningful player decision?
4. Can the item be deferred to a later phase or optional content pack?
5. If none works, what unique player value justifies net-new production?

Reuse must not flatten meaningful differences. A Boss with a genuinely different mechanic, a character with a distinct dramatic role or a creature that creates a new tactical choice may justify bespoke work. Reuse is a default investigation, not a mandate to make everything identical.

## 4. Value, uniqueness, cost and confidence

Evaluate proposed scope using a project-defined rubric. Useful dimensions include:
- player value and contribution to the core loop;
- uniqueness compared with existing content;
- reuse potential across systems or content;
- implementation and integration effort;
- bespoke art, animation, audio, writing and localization cost;
- dependency count and blast radius;
- save/data migration and backward compatibility;
- test surface and human review effort;
- maintenance and future-context burden.

Scores are decision aids, not objective truth. Define the scale and weights for the project, record evidence/confidence, and explain tradeoffs. Do not calculate a universal “game quality score” or auto-delete an item from a score alone.

## 5. Scope dispositions and priorities

Every candidate item receives a disposition:
- **keep:** belongs in the approved baseline;
- **reuse:** fulfilled by an existing item or shared system;
- **merge:** combine with another item while preserving intended player value;
- **prototype:** test an uncertain high-impact idea before committing;
- **defer:** valuable but not required for the current release;
- **remove:** does not justify its cost or conflicts with project pillars.

Use P0–P3 priorities:
- **P0:** required for the core experience, a release gate or a dependency of other P0 work;
- **P1:** materially improves the intended experience or completeness;
- **P2:** optional enhancement with limited impact on the core promise;
- **P3:** future, experimental or post-release possibility.

Priorities are relative to the project's release and stage. Do not force fixed numbers of P0/P1 items.

## 6. Complexity and dependency analysis

For each meaningful addition, inspect:
- upstream and downstream dependencies;
- shared state and ownership;
- new combinations and edge cases;
- asset/data authoring pipeline changes;
- UI, localization, save/load and accessibility impact;
- target-platform differences;
- automated and human test surface;
- integration order and rollback/migration needs.

A small-looking feature can have a large blast radius. Prefer an explicit dependency graph or table when multiple systems are affected. Detect cycles and ambiguous ownership early.

## 7. AI deliverability assessment

Assess the actual work, not an abstract claim that “AI can do it.” Consider:
- task boundaries and whether work can be decomposed into verifiable slices;
- repository/file access and current agent tools;
- code/runtime/build/test capability for the selected technology;
- context-window load and number of authoritative documents;
- cross-file dependencies and shared mutable state;
- availability of deterministic reproduction and acceptance checks;
- asset generation, import, licensing and review constraints;
- human judgment still required (fun, story quality, art direction, native language, accessibility);
- expected integration and regression cost.

Use a qualitative rating (low/medium/high risk) with evidence and assumptions. If evidence is insufficient, say unknown rather than inventing a precise delivery estimate.

## 8. Documentation and context budget

- Keep one canonical source for each rule or data set.
- Generate indexes, summaries and combined books from canonical sources rather than hand-maintaining duplicates.
- Load references only when the task needs them.
- Give agents bounded file sets, output contracts and phase goals.
- Keep decision logs concise and durable; do not store raw transcript dumps as project documentation.
- Use schemas, templates and scripts to enforce repeatable rules instead of repeating prose.

## 9. Scope-change control

Every scope increase records:
- what is being added and why now;
- the player value and unique decision/experience it creates;
- implementation, asset, integration, QA and maintenance cost;
- dependencies and affected systems/documents;
- evidence and confidence;
- the alternative considered (reuse, merge, defer, remove);
- any offsetting reduction or an explicit reason no offset is appropriate;
- approval status and baseline version.

Do not silently turn an illustrative recommendation into a hard requirement. Do not silently expand an approved baseline. If the user requests an addition, implement the requested change but still expose its impact and any useful tradeoff; do not block reversible work with unnecessary questions.

## 10. Phase and release gates

Plan from a complete, testable core slice outward:
1. validate the riskiest core-loop and technology assumptions;
2. build one vertical slice that exercises the key systems end to end;
3. prove the content-production and validation pipeline;
4. expand content in bounded, independently verifiable batches;
5. integrate and balance across the whole release;
6. reserve explicit time for accessibility, localization, performance, regression and human experience review.

A phase is complete only when its exit criteria and evidence are met. Do not define phases solely by map count or by a single subsystem if that hides cross-system integration.

## 11. Required outputs

For a large project or scope-changing request, produce:
- scope baseline and content inventory;
- keep/reuse/merge/prototype/defer/remove decisions;
- P0–P3 priority map;
- dependency and blast-radius summary;
- AI deliverability assessment and unknowns;
- phased delivery plan with exit criteria;
- scope-change record and validation report.

For a small request, use a lightweight version and avoid unnecessary bureaucracy.

