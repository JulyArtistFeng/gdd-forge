# 47 · Mechanic-Driven Boss Encounters & Hunt Knowledge

## Design promise

A boss is a learnable encounter, not a large health bar. Players should observe, form a hypothesis, test it, identify a counter and feel mastery. Borrow the *design value* of raid and dungeon encounters—phase rules, arena hazards, pattern recognition, coordinated mechanics, punish windows and escalation—then rebuild it for the game's own combat model. Do not copy another game's boss, phase script, animation, name or encounter layout.

## 1. Boss identity and origin are separate

Boss is an encounter role, not a species. Valid origins include beast, spirit beast, cultivator, named NPC, sect leader, transformed human, construct, puppet, artifact, formation, relic guardian, spirit, undead, environmental entity, disaster core, summoned entity and hybrid. Store species, ontology, faction, origin, encounter role and location as separate fields.

A boss dossier must define:

`boss_id / encounter_id / origin_type / region_id / narrative_role / arena_profile / visual_profile / phase_graph / unique_core_mechanic / tells / clue_sources / hypothesis_tests / counters / failure_consequences / recovery_windows / skill_rotation / add_rules / escalation / rewards / retry_rules`.

## 2. A fair signature mechanic

Every major boss needs at least one signature mechanic that changes player decisions. It must have:

1. A legible rule the player can learn.
2. At least two observable clues (pose, sound, arena, target marker, dialogue, combat log, formation or environmental change).
3. A fair low-risk test or an early encounter that teaches the rule.
4. A counterplay with a real trade-off.
5. A consequence for ignoring or misreading the tell.
6. A mastery payoff (interrupt, exposed core, safer turn, reduced pressure, alternate phase or resource advantage).
7. A fallback clue path so one missed line or NPC does not soft-lock progress.

Avoid arbitrary hidden dice checks, untelegraphed instant kills, unexplained immunities and external-wiki knowledge gates.

## 3. Turn-based translation

When the game is turn-based, communicate the next resolution boundary: enemy intent, target geometry, affected rows/columns/cells, stance, charge state or a clear “next enemy turn” cue. Do not design pixel-perfect real-time dodge windows unless a real-time input phase exists. A boss can still feel active through state changes, multi-step patterns, arena pressure and party coordination.

## 4. Boss Hunt Knowledge

Track knowledge per boss and per save:

- `UNKNOWN`: only rumor or identity.
- `OBSERVED`: one or more tells/patterns recorded.
- `HYPOTHESIS`: possible rules inferred.
- `TESTED`: a counter or theory attempted with an outcome.
- `CONFIRMED`: a counter has been validated.
- `MASTERED`: phase graph, reliable counters and advanced variants understood.

Each entry records evidence source, encounter seed/version, observed tell, proposed rule, test result, confirmed counter, confidence, timestamp and spoiler sensitivity. Evidence can come from field observation, bestiary, jade slips, manuals, NPC research, quest clues, battle logs and failed/successful attempts.

Do not reveal the full solution too early. Offer clue tiers through the world while preserving player discovery. Knowledge may unlock tactical hints, preparation options, codex entries, safer recognition or alternate strategies; it should not default to a flat damage buff.

## 5. Coverage rules: count what actually exists

Keep these counts separate:

- Unique boss entities.
- Boss encounter instances (one entity may have multiple encounters).
- Regional final/map-unlock bosses.
- Optional area bosses.
- Secret-realm bosses.
- Immortal-estate/relic guardians.
- Story/rival/faction bosses.
- Hidden/post-game bosses.

A secret realm must reference a designed boss profile in its content definition even when a run can extract, fail or end before the player reaches that boss. Store `boss_encounter_guaranteed` separately from `boss_id`. Do not count an encounter as “no boss” merely because a player can leave without meeting it.

Immortal estates are exploration spaces, not automatically secret realms; they may have guardians, puzzles or no combat. Do not inflate boss totals by counting ordinary elites or reusing the same entity under multiple names.

Every region designated to have a final boss references one stable boss ID and a resolution flag. If defeating that boss clears a regional disaster, the same ID must be used by the world-event profile and save-state transition.

## 6. Boss phase and reward integrity

Each phase defines entry condition, exit condition, changed rules, changed visuals, tell set, player counterplay and recovery path. Add summons/support units only when they reinforce the mechanic. Victory rewards are divided into first-clear progression rewards, repeatable material rewards and optional discovery rewards; first-clear unlocks must not be duplicated by farming.

## 7. Review gates

- 1.5-second boss recognition and black-silhouette test.
- Player can state what the boss is preparing to do.
- Each phase has a distinct tactical rule, not just higher numbers.
- The signature mechanic can be learned without an external guide.
- A failed attempt teaches something and does not soft-lock the run.
- Multiple viable party/build strategies exist.
- Unique-boss and encounter-instance counts reconcile with region/secret-realm/estate tables.
- Secret-realm boss references exist even if encounter is optional or avoidable.

Static validation checks coverage and references; paper combat and player tests establish fairness and mastery.

