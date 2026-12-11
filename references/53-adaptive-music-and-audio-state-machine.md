# 53 · Adaptive Music, Encounter Audio & Audio-State Arbitration

## Design promise

Music is a gameplay feedback system as well as an emotional layer. It must tell the player that the world has changed, make a Boss encounter feel dangerous, make a regional mythic companion discovery feel extraordinary, and return cleanly to the correct exploration state. Do not implement this as scattered scene scripts that each start and stop their own tracks.

## 1. Separate event identity from music presentation

Every music event has a stable event ID, source entity, event type, priority, lifecycle, cancellation condition and restore condition. The event system decides *what is happening*; the music director decides *what should be heard*. Combat, capture, quest and world-state logic remain authoritative and never depend on a track finishing.

Required event families:

- Exploration/region ambience.
- Boss foreshadowing and approach.
- Boss entrance/stinger.
- Boss combat.
- Boss phase change, escalation or enrage.
- Boss victory, defeat, retreat and post-combat recovery.
- Regional-mythic companion foreshadowing, discovery, reveal and encounter.
- Capture/recruitment success or failure where it adds meaningful feedback.
- Scripted narrative/cutscene override.
- Pause, loading, save restoration and audio-settings changes.

A Boss and a regional-mythic companion are encounter roles/identity classes, not music genres. Do not give them the same emotional treatment.

## 2. Emotional and musical identity

**Boss music** should communicate threat, pressure, scale and tactical urgency. Its theme may evolve through rhythm, percussion, harmonic tension, instrumentation, density or motif variation as the Boss changes phase. Major story/region-final/secret-realm Bosses should have a recognizable authored identity; lesser encounters may use a coherent family theme with a distinctive motif or layer.

**Regional-mythic companion discovery music** should communicate wonder, rarity, mystery and reward. It should not simply reuse the Boss battle track. Give each region's mythic companion a recognizable motif or region-specific variation. A short discovery cue can lead into a fuller reveal/encounter theme; a capture/recruitment cue is optional when it adds emotional value.

A mutated regional-mythic companion remains the same mythic identity plus an independent mutation state. Mutation may add a layer, timbral variation, alternate motif or visual/audio accent, but must not silently replace the companion's identity theme or make mutation synonymous with rarity.

## 3. Authoritative music state machine

Use one music director with explicit states and event ownership, for example:

`EXPLORATION → FORESHADOW → DISCOVERY_STINGER → MYTHIC_REVEAL → MYTHIC_ENCOUNTER → EXPLORATION`

`EXPLORATION → BOSS_APPROACH → BOSS_INTRO → BOSS_COMBAT → BOSS_PHASE_n → BOSS_VICTORY → POST_EVENT → EXPLORATION`

Also define cancellation, interruption, pause, scene unload, player retreat, capture failure, death, reload and cutscene override. Every transition specifies:

- triggering event and authoritative owner;
- entry/exit conditions and whether it is one-shot or persistent;
- selected music cue/stems and loop points;
- transition style and fallback;
- what happens to lower-priority active/queued events;
- what state restores when the event ends or is cancelled.

Never let a stale scene callback restore an obsolete track after a newer event has taken ownership.

## 4. Priority arbitration and overlap

Use a single priority policy rather than independent `play()` calls. The exact numeric weights are project tuning, but the ordering must be explicit. A recommended default ordering is:

1. Critical scripted/cinematic music override.
2. Active Boss combat and Boss phase music.
3. Boss entrance/transition stingers.
4. Regional-mythic reveal/discovery.
5. Ordinary battle.
6. Regional world-event tension.
7. Exploration/ambient music.

The critical invariant is: active Boss combat must not be replaced by a lower-priority rare-companion discovery cue. If a mythic companion is discovered during Boss combat, record the discovery event and defer its reveal music until the Boss encounter ends, provided the companion is still present and the discovery remains valid. If it is no longer valid, expire the queued cue cleanly. A brief non-musical UI/audio notification may acknowledge the discovery without stealing the Boss theme.

When a higher-priority event ends, re-evaluate the current world state; do not blindly resume the track that happened to be playing before the event. This avoids resuming music for a defeated Boss, departed companion or resolved disaster.

## 5. Transitions, stems and mixing

Prefer authored loop points and compatible tempo/key/harmonic arrangements. Where practical, transition at a bar/phrase boundary; use a short crossfade or a deliberate stinger for events that cannot wait. Hard cuts are reserved for authored shock moments, not routine scene changes.

Possible adaptive layers include a base harmonic bed, motif, pulse/percussion, low-frequency tension, high-intensity layer and phase-specific accent. Add layers only when they improve the emotional arc; more stems are not automatically better.

Separate music, ambience, SFX and dialogue buses. Define ducking rules so important telegraphs, dialogue and combat feedback remain audible. Avoid clipping, sudden loudness jumps, long unintended silence, phase cancellation and mismatched loop points. Music must not mask a Boss telegraph or accessibility-critical cue.

## 6. Save/load, scene ownership and idempotence

Persist authoritative encounter/world state, not merely the last track filename. On load, reconstruct the correct music from the current world state:

- if a Boss encounter is active and resumable, restore the correct phase theme;
- if a regional-mythic discovery is still active and valid, restore its appropriate discovery/reveal state;
- if the Boss was defeated, the companion left, or the disaster was resolved, do not resurrect its old music;
- if no special event is active, restore the region's exploration theme.

Starting, ending or replaying an event must be idempotent: duplicate callbacks cannot stack two copies of a track, double-queue a cue or leave the music director in a stale state. Scene unload and application suspend/resume must release or restore resources safely.

## 7. Accessibility and player controls

At minimum provide independent master/music/SFX/dialogue volume controls and a way to reduce or disable dynamic music intensity without disabling gameplay information. Keep critical telegraphs available through visual/other audio channels. Avoid relying on pitch, stereo position or color alone. Test mono playback, low volume, headphones/speakers and reduced-intensity settings.

## 8. Approved-target resource policy

Do not select a platform through an audio budget. If targets are undecided, keep resource estimates provisional and defer platform audit until targets are declared. Define limits only for approved platforms for loaded music memory, concurrent layers, stream count, decode cost, preloading window, compression, sample rate and fallback behavior. Stream long-form music where appropriate; preload only the next likely cue/stems; unload unused regional packs. A constrained target may reduce secondary layers or use a simpler mix, but must preserve the identities of the events actually in scope. Bosses and companions are optional. Set explicit target_platforms in new manifests; legacy budget keys are declarations, not evidence of approval.

All audio assets must be original, properly licensed or otherwise cleared for the intended distribution. Never extract or reuse copyrighted game music merely because it is a reference.

## 9. Required music profile data

Each profile records:

`music_profile_id / event_type / source_entity_id / cue_id / stem_set_id / priority_tier / loop_policy / transition_profile_id / mix_profile_id / ducking_policy / platform_variants / accessibility_variants / asset_rights / restore_policy`.

Boss profiles link entrance, combat, phase and victory cues (phase cue may be a stem/variation of the combat theme). Every regional-mythic companion links discovery, reveal and encounter cues or documented shared motifs. The profile must state whether a cue is unique, family-shared or a variation.

## 10. Verification gates

Automated/integration checks must verify:

- Every required Boss and regional-mythic companion references valid music profiles.
- Boss combat outranks mythic discovery in overlapping events.
- A deferred mythic cue plays only if its event is still valid after Boss victory.
- Boss victory, retreat, defeat, capture, scene unload, pause/resume and save/load reach the correct music state.
- Duplicate triggers do not duplicate players, queue entries or callbacks.
- All referenced audio resources load; loop and transition metadata resolve.
- Budgets and fallback profiles exist for each declared target, without requiring any additional platform.
- Music volume and reduced-intensity settings affect the intended buses/layers.

Human listening tests must separately judge emotional fit, memorability, loop fatigue, telegraph audibility, transition smoothness and whether players understand the event without UI text. A passing state test cannot prove a track feels tense, wondrous or moving.

