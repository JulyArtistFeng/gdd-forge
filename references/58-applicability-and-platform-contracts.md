# Applicability and platform contracts

Use this reference when selecting audits or migrating an existing manifest. These are Skill infrastructure rules; examples do not change any project's canon.

## Independent decisions

Record technology and platform decisions separately. Each can be `undecided`, `proposed`, `approved` or `locked`. An engine candidate or a resource-budget example is not a user-approved decision. Approved/locked platforms need explicit targets; undecided platforms have no selected targets. Proposed targets remain proposals.

The technology-profile schema supports `platform_decision: {status, selected_targets, rationale}`. Existing project/requirements platform lists remain source declarations; absence of the new record is not implicit approval of another platform. Do not auto-migrate existing source documents or games.

## Audit selection

Run an audit only when its feature family is relevant. A music audit is not required for a paper prototype; a Boss dossier is not required for a noncombat game. An applicable manifest must still resolve every supplied reference. Turning off a requirement must not hide broken supplied data.

| Audit | Explicit applicability |
|---|---|
| Adaptive music | `target_platforms` lists only declared targets; `platform_budgets` has entries for them. Boss/companion lists may be empty. Events and priority tiers are project-defined. |
| Content coverage | `coverage_policy` has boolean `region_final_bosses`, `regional_mythic_pets`, `secret_realm_bosses`. Set false for absent features; omitted flags retain the legacy RPG contract. |
| Presentation | `presentation_policy` has boolean `equipment`, `rarity_aura`, `pet_realm_aura`, `transport`, `bosses`, `world_events`. Disabled empty modules need no invented content. Omitted flags retain legacy requirements. |
| Narrative | Use for an applicable authored-story structure. Do not fabricate chapters, antagonists or dialogue for games without narrative to satisfy it. |

For new audio manifests always declare targets. Legacy audio manifests without `target_platforms` infer only the existing budget keys and emit a warning; no PC/mobile target is invented. If targets are still undecided, keep draft estimates separate and defer the production audio audit.

`rarity_grades` and `required_traversal_modes` may express project-specific presentation contracts. With an explicit presentation policy, colors/modes are derived from the declared project data rather than imposing six colors or mounts. Pet progression auras still derive from the pet's own progression; their color is project-defined.

## Persistent event resolution

The legacy default is `resolution_kind: boss_defeat`, retaining region-final Boss linkage and `resolved_on_boss_defeat: true`. For a repair, quest or other approved trigger, use `resolution_kind: project_trigger`, `resolution_trigger_id` resolving in root `resolution_trigger_ids`, and `permanent_resolution: true`.

These fields establish a structural contract only. Verify transitions from every prior state, cancellation of active effects/timers, duplicate triggers and save/load with appropriate behavioral tests. A declared trigger ID does not prove runtime dispatch.

Never replace a user's existing trigger, platform, palette, content count or stack merely to match a historical example.
