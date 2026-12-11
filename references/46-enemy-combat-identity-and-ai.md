# 46 · Enemy Combat Identity, Taxonomy & AI

## Purpose

Every hostile combat entity must be distinguishable by what it makes the player decide, not merely by its name, element, portrait or stat multiplier. This module covers wild creatures, beasts, monsters, hostile spirit pets, cultivators, combat NPCs, guards, elites and bosses.

## 1. Lock the world's creature taxonomy first

Do not use *beast*, *monster*, *spirit beast*, *demon beast*, *aberration*, *pet* and *enemy* as interchangeable labels. Define a project glossary with separate dimensions:

- **Biological/species identity:** what the entity is and how it reproduces, feeds, grows and inhabits the world.
- **Cultivation/ontological state:** mortal animal, spirit beast, demonized beast, elemental being, construct, spirit, undead, transformed cultivator, etc.
- **Social status/intelligence:** instinctive, trainable, sapient, organized, faction member, named individual.
- **Relationship to the player:** wild, neutral, hostile, recruitable, capturable, rideable, summonable or story-protected.
- **Encounter function:** scout, bruiser, controller, support, ambusher, elite, guardian, boss or hazard.
- **Narrative label:** the in-world term used by scholars, villagers, sects and the creature itself.

A hostile encounter role does not automatically make a species a monster. A spirit beast is not automatically a pet. A cultivator who transforms into a beast does not become a normal wild spawn. Record exceptions and regional naming conventions.

## 2. Required combat profile

Every combat-capable entity receives a stable profile:

`entity_id / species_id / ontology_tags / faction_id / intelligence_tier / relationship_tags / encounter_role / stat_profile / growth_profile / skill_loadout / behavior_state_graph / target_priority / formation_role / resistances / vulnerabilities / telegraphs / counterplay / drops / capture_or_recruit_rules`.

For a combat NPC, also record school/doctrine, rank, personal objective, reason for hostility, retreat/mercy rules, knowledge boundary and post-fight state. For a wild creature, record habitat, daily activity, social pattern, perception range, movement and field interaction.

## 3. Differentiate the decision, not the label

Compare entities across at least these dimensions:

- Stat distribution and growth curve (not only total power).
- Skill function: target geometry, timing, status, resource, cooldown, interruptibility and counterplay.
- Behavior policy: target selection, guarding, pursuit, retreat, ally protection, setup, punish and adaptation.
- State transitions: idle, alert, charging, guarding, exposed, enraged, channeling, staggered, recovering, fleeing, summoning or protecting.
- Defensive profile: resistance, immunity, break threshold, status susceptibility and conditional defense.
- Encounter context: formation, support link, terrain, environmental hazard and morale/cohesion.
- Field behavior: patrol, ambush, warning display, territorial response, flee threshold and capture approach.

A different name, element, color, skill animation or damage coefficient is not enough if the same optimal player action answers both enemies.

## 4. AI policy contract

Describe enemy decisions as readable priorities or a small state machine, not opaque prose such as “uses skills intelligently.” Each policy must define:

1. Candidate actions and legal targets.
2. Priority conditions and tie-break rules.
3. Resource/cooldown checks.
4. State entry/exit conditions.
5. Interrupt and recovery behavior.
6. Telegraph timing and what the player can infer.
7. Fallback behavior when the preferred action is unavailable.
8. Deterministic seed/replay requirements where randomness is used.

Example priority structure: protect a low-HP ally → interrupt a charging player → exploit a marked target → use signature skill when its setup is ready → basic action. The exact order is entity-specific and must be justified by its training, instincts or personality.

## 5. Shared skills and faction identity

Shared skills are legitimate when explained by a common teacher, manual, lineage, sect doctrine, military unit or species instinct. Record the shared source. Then differentiate individuals through specialization, skill variant, tactical priority, equipment, formation, risk tolerance or encounter rules. Do not randomly vary every member of a faction just to make a table look diverse.

Combat NPCs must not all become “same three skills, different stats.” A low-ranking disciple can be mechanically simple while still expressing a school identity; a named rival should normally have a personal signature or a meaningful use of shared doctrine.

## 6. Balance and fairness

- Difficulty must not come solely from inflated HP, attack or resistance.
- Telegraphs must communicate target, affected area, turn boundary and counterplay.
- No mandatory encounter should require an untelegraphed immunity or one missable item.
- Test at least two viable player builds and multiple party/loadout compositions.
- Check status-lock loops, infinite healing, enemy action denial, AI target oscillation and dead turns.
- Give a failed attempt useful information or a recoverable state; do not punish learning with irreversible loss unless explicitly promised.

## 7. Audit gates

- Every battle-triggered entity references one valid combat profile.
- Every skill ID resolves to a defined effect and tactical decision.
- No unrelated entities share a complete combat signature without a documented reason.
- Every state has valid entry, exit, duration, interruption and save/reload semantics.
- Creature taxonomy, tamability, rideability, capture and recruitment rules do not contradict each other.
- The player can explain the key difference between nearest-sibling enemies after an encounter.

Machine audits detect missing fields and exact collisions. Paper combat and playtests are still required to establish whether the AI feels fair, legible and interesting.

