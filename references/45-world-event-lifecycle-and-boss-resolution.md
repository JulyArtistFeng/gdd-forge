# 45 · Regional World-Event Lifecycle & Boss Resolution

## Purpose

A regional hazard is a world-state system, not a repeating particle effect. Its lifecycle must be deterministic, save-safe, fair while the player cannot act, and connected to regional progression. If the region's final boss is meant to restore the area, defeating that boss must permanently resolve the recurring event for that save state.

## 1. Event state machine

Use an explicit state machine:

`READY → ACTIVE → COOLDOWN → READY`

and a terminal progression state:

`READY | ACTIVE | COOLDOWN → RESOLVED`

`RESOLVED` means the region's recurring disaster has been permanently cleared by its designated progression condition. It is not a short cooldown.

## 2. Timer semantics

Do not write “minutes” without defining the clock.

Choose and document one of:
- active gameplay time;
- simulation/world time;
- wall-clock time.

For a player-facing field hazard, active controllable exploration time is the recommended default: advance while the player is in an active, controllable overworld scene; pause during menus, dialogue locks, cutscenes, loading, turn-based battle, scripted control locks and offline time. Define whether map transitions advance the timer. Save the remaining duration/cooldown and resume deterministically.

Do not silently treat an existing calendar clock as an event clock. If the project uses both `world_time_minutes` and an active-exploration timer, give them distinct fields and explicit conversion rules. Event active duration and cooldown are independent tuning parameters; assess both the duty cycle (`active / (active + cooldown)`) and the absolute time between events. A high cooldown can make the event effectively invisible; a high duty cycle can turn exploration into constant hazard avoidance. Mark proposed values `[PH]` until playtested.

The project's timer values are tuning parameters. Preserve user-authored values unless the user permits tuning; if tuning is permitted, explain the expected player-facing change and label the new value `[PH]` until playtested.

## 3. Boss-based regional resolution

Each event profile must define `resolution_boss_id` and `resolution_flag`.

On the first valid victory over the designated region-final boss:

1. set the boss defeat flag;
2. set the region event state to `RESOLVED`;
3. clear any active hazard cells and stop hazard damage immediately;
4. cancel the current cooldown and prevent future event scheduling in that region;
5. save the resolved state;
6. trigger the region's recovery presentation and NPC reaction pool.

The rule applies even if the event was inactive when the boss was defeated. Re-entering the region must not restart the event. New Game+ may reset it only if the game's New Game+ design explicitly resets that region's boss and world-state flags.

Do not confuse the recurring disaster with ordinary weather, environmental ambience or regular enemy encounters. Resolving the disaster does not erase the region's natural climate or make all hostile creatures disappear.

## 4. Fairness and world integration

- Never place hazard cells on the only route to a mandatory objective, a quest interaction anchor, a safe zone, a boss arena or an extraction point.
- Telegraph the affected area through at least two channels (shape/animation, sound, text/icon); do not rely on hue alone.
- Do not apply damage while the player is unable to control the character.
- Store event seed, cycle index, active cells, phase, remaining time and resolution flag.
- Loading a save must not reroll the active hazard or move it under the player.
- Boss victory changes the region's ambient state, NPC lines, hazard visuals and quest availability consistently. It must not silently rewrite completed quest rewards or already generated encounter drops.

## 5. Regional recovery is a narrative beat

The first safe return after boss victory should communicate that the region has changed. Define:

- what stops (the disaster pattern, damage, warning cue);
- what remains (natural weather, ordinary ecology, normal encounters);
- what becomes possible (safe route, new gathering node, NPC service, restoration quest);
- who notices and what they know;
- what the recovery means for the chapter theme and character arcs.

Avoid a single generic line repeated by every NPC. Use the knowledge and voice ledgers.

## 6. Review and test gates

- Active duration ends at the exact configured boundary.
- Cooldown begins after the event ends and is scoped per region.
- No new event starts during cooldown.
- Boss victory during ACTIVE clears the hazard immediately.
- Boss victory during COOLDOWN sets RESOLVED and prevents the next cycle.
- Boss victory before the first event prevents the first spawn.
- Re-entry and save/load preserve RESOLVED.
- New Game+ behavior is explicit.
- No hazard can soft-lock main quest, extraction or map navigation.
- Recovery dialogue and world visuals match the saved region state.

## 7. Evidence

Static tests can verify state transitions, flags and spawn exclusions. Simulation can test timer boundaries and save/load. Only playtests can show whether the event duration, warning window, damage and cooldown create a fair and memorable exploration rhythm.

