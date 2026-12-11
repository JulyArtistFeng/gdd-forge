# 44 · Equipment Manifestation, Orbit Layout & Combat VFX

## Purpose

Equipped artifacts must be visible world state, not merely inventory data. Switching a mount, transport artifact or battle-slot artifact must produce a corresponding visible change in the field. In battle, artifacts must communicate readiness, automatic activation and effect resolution without changing combat rules.

## 1. Equipment presentation contract

Every equippable field-visible item must define:

`item_id / equipment_channel / display_profile_id / traversal_mode / slot_type / orbit_ring / orbit_index / projected_scale / depth_layer / idle_motion / activation_motion / return_motion / rarity_aura_profile / occlusion_policy / mobile_lod / accessibility_alternative`.

The visual state must be derived from the authoritative equipment state. Do not maintain a separate visual-only loadout that can drift from the equipped items.

## 2. Three mutually exclusive traversal modes

`FOOT | MOUNT | TRANSPORT_ARTIFACT`

- **FOOT:** no mount or transport artifact is active.
- **MOUNT:** the selected mountable spirit pet is visibly ridden. Its species, form, scale, saddle/ornament and movement animation must match the selected pet instance.
- **TRANSPORT_ARTIFACT:** the selected transport artifact is visibly used as the movement platform. The basic flying sword may show the protagonist standing/hovering on it, but its game rules remain movement-speed-only.

Only one traversal mode is active at a time. Switching mount/transport mode updates the world model and movement animation immediately. The inactive traversal item remains owned/equipped in its own inventory slot but is not simultaneously ridden.

### 2.1 Speed-only transport artifact (bicycle-equivalent)

A basic transport artifact such as a flying sword may exist solely to increase overworld movement speed. It is a traversal presentation mode, not a map key or a universal flight ability.

Required contract:
- `effect=move_speed_only` and a tunable `movement_speed_multiplier`.
- `map_unlock=false`, `terrain_bypass=false`, `combat_effect=false`, `secondary_effects=[]`.
- No traversal tags, no water/height/cliff/locked-gate bypass, no hidden-item detection and no hazard immunity.
- It changes movement speed only on already walkable world routes. Collision, map unlock, story gates and region access remain authoritative.
- Its world model is visibly distinct (for example, the protagonist rides/stands on a low-hovering sword); switching to another transport artifact changes the exact displayed model.
- It must not be confused with a battle-slot flying sword artifact that attacks automatically. Use separate stable IDs and item categories.

The speed multiplier is a project tuning value, not a universal Skill default. Label it `[PH]` until measured against walking time, encounter rate and route length.

Entering battle, indoor-only scenes, dialogue lock scenes, cutscenes or extraction instances may automatically suspend traversal mode; the chosen mode is restored when the player returns to a compatible field scene unless the design explicitly says otherwise.

## 3. Battle-slot artifact manifestation

Every equipped active and passive battle artifact must have a visible identity in the field and battle scene.

A readable default for high slot counts:

- Active artifacts use full authored item models in the inner orbit.
- Passive artifacts use individually identifiable miniature manifestations/seal projections in the outer orbit.
- Each slot has a stable orbit anchor and ordering rule. The exact layout adapts to the equipped count, character facing and mount/transport bounds.
- For a project-approved high-slot layout (for example 5 active + 10 passive slots), consider two orbit layers rather than stacking all objects at one point. These counts are illustrative, never a default or cap. Do not hide an equipped artifact merely because the player is on mobile; reduce particle count and projection size before removing identity.
- If a project chooses a different slot cap, recalculate the layout and clutter budget rather than copying these counts.

Each artifact must remain identifiable by its silhouette, ornament or signature mark. A generic colored orb is not an acceptable substitute for every artifact.

## 4. Automatic casting sequence

Combat logic resolves first and emits a structured event. The presentation layer then plays the matching animation:

`idle_orbit → readiness_pulse → orbit_break → windup → travel_or_area_motion → impact → return_to_orbit`.

Rules:

- Only play a cast animation when the combat event confirms that the artifact actually triggered.
- Cooldown, trigger conditions, target, RNG, damage and status are resolved by the combat system, not by animation timing.
- A skipped, shortened or interrupted animation cannot alter combat results.
- Passive artifacts do not fake an active cast. They pulse, rotate, shield, flash or emit their own signature response when their passive effect actually triggers.
- Every artifact needs a distinct motion/effect grammar. Reusing one generic projectile for every item defeats item identity.

## 5. Rarity aura and pet realm aura are separate channels

Artifact aura is driven by artifact grade. The project palette remains the single source of truth for grade colors (white, green, blue, purple, gold, red). Each grade also needs a non-color cue such as ring geometry, particle shape, pulse cadence or orbit behavior.

A spirit pet at Nascent Soul stage or above receives a golden **realm aura** around its body. This is not the same thing as a gold-grade artifact aura:

- artifact aura is attached to the artifact model and follows its orbit;
- pet realm aura wraps the pet body and follows its animation;
- the two use different particle shapes/motion so players do not confuse rarity with realm.
- The threshold is derived from the pet's own realm, not the protagonist's realm.
- The aura is cosmetic/readability feedback unless a separate gameplay effect is explicitly specified.

## 6. Pixel-art and performance constraints

- Aura is built from authored pixel rings, palette-limited emissive pixels, small sprite particles or low-resolution shaders; do not introduce soft blur/bloom that breaks the pseudo-pixel style.
- All approved platforms share equipment identity, aura color and trigger logic. A constrained target may lower particle count, update rate or secondary sparkle count, but must not hide which item is equipped. This does not add PC or mobile as a target.
- Respect camera framing and character silhouette. The player, mount and target selection remain readable.
- Provide settings for reduced motion, reduced flashes and lower particle density.
- Never use a full-screen flash as the only confirmation that an artifact activated.

## 7. State and event interface

Suggested presentation events:

- `loadout.visual_changed`
- `traversal.mode_changed`
- `mount.visual_mounted`
- `mount.visual_dismounted`
- `artifact.orbit_entered`
- `artifact.cast_started`
- `artifact.cast_impact`
- `artifact.cast_returned`
- `artifact.passive_triggered`
- `pet.realm_aura_changed`

The event payload includes stable entity/item IDs and the source combat or equipment transaction ID. UI/VFX consumes events; it never writes back to the loadout or combat state.

## 8. Review tests

- Change mount in the field: the visible mount changes to the exact selected pet.
- Change transport artifact: the visible transport model changes; speed-only items do not gain traversal or gate powers.
- Change any battle-slot artifact: its exact manifestation changes in the orbit.
- Enter battle: all equipped battle artifacts are visible; active artifacts animate only when their logic trigger fires.
- Compare grades: aura colors follow the grade palette and remain distinguishable without color alone.
- Raise a pet to Nascent Soul: its own golden realm aura appears; a lower-realm pet does not inherit it from the protagonist.
- Test the approved maximum slots at the smallest supported viewport on each approved target; no essential item identity is hidden.
- Disable/reduce motion: all equipment remains identifiable and the animation can be safely reduced.

## 9. Optional implementation evidence

Load this engine-specific example only after the project approves that technology; do not infer an engine or platform from it.

Godot 4's `GPUParticles2D` and shader-particle systems can support selected 2D aura and trail effects, but they are not mandatory. Keep a CPU-compatible or sprite-animation fallback if the target renderer/device requires it. Benchmark the maximum simultaneous orbit objects and particles on representative devices for the approved targets.

