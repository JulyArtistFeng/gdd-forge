# 48 · Regional Mythic Companions & Independent Mutation Axis

## Core rule

Every explorable region/map must define at least one region-exclusive ultra-rare companion. The regional-mythic identity and the mutation state are independent axes. A regional mythic companion may also be mutated; an ordinary companion may also mutate. Never use “mutated” as a rarity tier or “mythic” as a mutation state.

## 1. Two independent data axes

**Identity/acquisition axis** (project labels may differ): common, uncommon, rare, regional-mythic, event-exclusive.

**Mutation axis:** baseline, mutated variant, special mutation, or another explicitly defined state.

Store separate fields such as `identity_class` and `mutation_state`. Do not encode both in a single enum, ID prefix or color. A mutation must not overwrite species identity, ownership ID, growth history or original acquisition source.

## 2. Regional mythic companion dossier

Required fields:

`pet_id / species_id / exclusive_region_id / identity_class / mutation_state / mythic_identity_rationale / silhouette_signature / portrait_profile / field_model_profile / battle_model_profile / animation_set / material_palette / vfx_profile / base_stat_profile / growth_curve / aptitude_caps / skill_pool / signature_skill / tactical_role / acquisition_routes / spawn_conditions / clue_sources / pity_or_research_support / mutation_compatibility / evolution_stages / balance_budget`.

## 3. Quality bar: visibly and mechanically exceptional

A regional mythic pet cannot be a normal pet with a recolor and a multiplier. It needs:

- A memorable silhouette, premium portrait and authored model details.
- A refined field/battle presentation and signature animation.
- A distinct stat distribution, higher regional power ceiling and growth curve.
- A unique skill pool and at least one signature tactical decision.
- A strong ecological, historical or narrative reason for belonging to that region.
- A rare acquisition story that feels worth remembering.

“More advanced” should be expressed through higher potential and distinctiveness, not only larger numbers. Keep ordinary pets relevant through specialist roles, lower investment, team synergies, utility, accessibility or matchup advantages. Compare the mythic pet against the region's normal roster and the strongest pets in the previous/next progression band.

## 4. Fair rarity, not blind grind

Possible routes include rare field appearance, ecology/time/weather conditions, hidden habitat, investigation, a quest chain, a special encounter, a boss-linked clue, a relic/estate discovery, breeding/egg route or a one-time world event. Prefer at least two discovery channels where the design allows it.

If odds are extremely low, provide transparent clues, research progress, independent pity or a deterministic alternate route. Do not let a single missable NPC line or a single random roll permanently lock the pet. A rare companion should be difficult to find, not difficult to understand.

## 5. Mutation compatibility

For every mythic pet, specify whether each mutation can apply and what it changes:

- Cosmetic-only: anatomy, proportions, palette, materials, appendages, animation or aura; no hidden stat change.
- Gameplay-affecting: explicit stat/aptitude/skill changes, acquisition odds, power budget, inheritance, trade-offs and UI disclosure.
- Incompatible: the reason a mutation cannot apply, and whether that is lore, animation or balance driven.

Mutation must not silently reset a pet, remove a signature skill, invalidate save data or create an unintended stronger duplicate. If mutation is cosmetic, the combat signature remains identical; if it changes gameplay, the difference is documented and tested.

## 6. Coverage and quality gates

- Every required region has at least one unique regional-mythic pet ID.
- Each pet's `exclusive_region_id` matches the region registry.
- No regional-mythic ID is reused across regions unless the game explicitly models a shared species with separate individual IDs.
- Identity and mutation fields are independent and both persist in saves.
- Portrait/model/animation/stat/growth/skill profiles are all present.
- Nearest-sibling comparison proves meaningful visual and tactical difference.
- Every approved target retains silhouette and signature animation; constrained devices may reduce secondary particles only. No additional platform is implied.
- Acquisition fairness and power budget are reviewed.

Static checks establish coverage, not whether a creature is memorable. Visual blind tests and balance playtests remain required.

