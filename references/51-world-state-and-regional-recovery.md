# 51 · World-State, Regional Recovery & Cross-System Consequences

## Purpose

A world event is complete only when the game remembers it and the rest of the world responds. A cleared disaster should change the region's state, not merely switch off a particle effect.

## 1. Event and region state are separate

The regional disaster lifecycle is defined in reference 45. This module defines how that lifecycle connects to progression systems. Keep separate fields for:
- disaster event state (READY/ACTIVE/COOLDOWN/RESOLVED);
- regional progression state (locked/accessible/cleared/restored/postgame);
- ordinary climate and ecology;
- quest and NPC state;
- New Game+ reset state.

Do not let a region's normal rain, snow, wind, tides or ordinary enemy population disappear merely because its recurring disaster is resolved.

## 2. Victory propagation contract

When the region-final Boss is defeated, the game must atomically update:
1. boss first-clear flag and progression unlock;
2. regional disaster state to RESOLVED;
3. active hazard cells, warnings and damage to none;
4. event timer/cooldown and future spawn scheduling to stopped;
5. safe routes, gathering nodes, services or restoration content as designed;
6. NPC knowledge/dialogue pools and faction response;
7. quest prerequisites, completion conditions and available follow-ups;
8. save data, event history and map presentation.

The boss ID and region ID must be shared across the boss registry, event profile, quest graph, NPC state and save schema. Avoid duplicating names as free text.

## 3. Recovery beat

The first return after resolution is a narrative event. Specify:
- what the player notices immediately;
- what remains dangerous or unchanged;
- who reacts first and why;
- what new route/service/resource becomes possible;
- what the recovery costs or fails to restore;
- what follow-up quest, dialogue or environmental story appears.

Do not have every NPC repeat the same “peace has returned” line. Use knowledge boundaries, relationship state and faction perspective. Some characters may distrust the restoration, lose income from the old disaster, or disagree about rebuilding.

## 4. Seven-event or multi-region coverage

When a project declares several regional disasters (for example, seven independent regional systems), create a coverage table with one row per event and link each to:
- owning region;
- event profile and clock;
- active/cooldown tuning;
- hazard cells and safe-route rules;
- resolution Boss;
- permanent resolution flag;
- NPC/quest/environment reactions;
- save/load and New Game+ tests.

Do not infer that all nine maps have disasters merely because seven are planned, or that all disasters share the same timing. Tune duration and cooldown per hazard density, map size, player mobility and safe-route availability. Mark untested values `[PH]`.

## 5. Save integrity and migration

Persist event state, cycle index, remaining active/cooldown time, event seed, resolved flag, boss victory and recovery-stage flags. On load, validate that:
- RESOLVED dominates READY/ACTIVE/COOLDOWN;
- a defeated resolution Boss cannot re-enable the event;
- an active hazard cannot spawn beneath the player;
- missing/renamed IDs are migrated or safely disabled;
- New Game+ resets only the states explicitly listed by its rules.

Do not derive permanent resolution from a timer or a temporary visual. The saved progression flag is authoritative.

## 6. QA matrix

Test Boss victory while event is READY, ACTIVE and COOLDOWN; Boss victory before the first event; save/load before and after resolution; map re-entry; New Game+; quest acceptance before and after; NPC dialogue after skipped scenes; UI/map readability on approved targets; and a player unable to move during transitions. Static tests verify state contracts; simulation verifies timers and save transitions; playtests verify the recovery beat feels meaningful.

