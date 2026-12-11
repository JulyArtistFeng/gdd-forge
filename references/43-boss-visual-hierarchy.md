# 43 · Boss Visual Hierarchy & Readability

## Purpose

A boss must read as a boss before the player reads its name or health bar. “Bigger” and “more particles” are not sufficient by themselves. Boss identity is a coordinated contract across silhouette, scale, anatomy, materials, animation, arena staging, telegraphs, audio and phase changes.

## 1. Boss visual identity contract

Every boss dossier must define:

`boss_id / region_id / narrative_role / species_or_faction / body_plan / silhouette_signature / projected_scale / footprint / signature_features / material_layers / palette_tokens / idle_motion / entrance / attack_telegraph / cast_motion / hit_reaction / phase_change / defeat_motion / arena_staging / audio_signature / readability_notes / asset_budget / platform_lod`.

Do not approve a boss whose only differences from a normal enemy are name, HP, damage, hue or a larger sprite.

## 2. Recognition hierarchy

At the normal gameplay camera and the smallest supported screen:

1. **Silhouette first:** the boss has a recognizable outline that does not collapse into the common enemy family.
2. **Scale or staging:** non-humanoid bosses should normally occupy a larger projected body mass/footprint than ordinary enemies. A starting proposal is 1.5–2.2× ordinary-enemy projected height or footprint, not a universal rule. Humanoid bosses may remain near human scale, but must gain a distinctive costume silhouette, stance, material hierarchy, arena framing or supernatural presence.
3. **Signature features:** at least two visible features unique to that boss (for example crown horns, asymmetrical wings, segmented tail, floating seal rings, exposed core, ritual mantle). A generic aura is not a signature feature.
4. **Material and detail hierarchy:** reserve the highest detail density, strongest material contrast and most deliberate animation accents for bosses. Do not add noise everywhere; detail must reinforce anatomy and identity.
5. **Entrance and audio:** a boss entrance has a short, authored reveal beat and a unique audio motif. Do not delay control excessively; skip/fast-forward must be supported where appropriate.
6. **Battle readability:** HP bar, target outline, telegraph and arena footprint remain readable without relying on color alone.

## 3. Telegraph and action readability

For each dangerous action, specify:

- the tell (pose, body part, environmental cue or target marker);
- the target geometry and affected cells;
- the response window or turn boundary;
- the actual effect;
- the counterplay;
- the failure state if the player ignores it.

In turn-based combat, telegraphing can occur in the preceding enemy turn, an explicit intent icon, a pose change or a target-grid preview. Do not import real-time dodge windows into a turn-based system unless the game actually has a real-time input phase.

Boss phase changes must change at least one meaningful visual layer (posture, anatomy, armor state, orbiting seals, arena state or animation set), not merely recolor the health bar.

## 4. 2.5D pseudo-pixel production constraints

- Keep boss and ordinary enemy sprites on the same logical pixel grid, camera projection, outline grammar and light direction.
- Enlarge the boss by authored anatomy and footprint, not by nearest-neighbor scaling a small normal enemy sprite.
- Use layered sprite parts, authored animation frames, palette-limited emissive pixels and controlled particles; avoid blur, soft bloom, 3D volumetric fog and high-frequency noise that breaks the pixel style.
- The boss may overlap a larger visual area, but its gameplay footprint, target cells and collision rules must be explicit and must not make selection ambiguous.
- Use foreground/background layers to create scale without hiding the player or target grid.

## 5. Reusable family versus unique identity

A boss may reuse a species rig or animation base, but its final `boss_visual_profile_id` must be unique. Reuse locomotion or attack primitives only when the anatomy supports them. Do not make every regional boss “the same monster with a crown.”

A humanoid yaoguai must retain its species-readable features. Human form does not erase its taxonomy, aura, behavior or faction rules.

## 6. Review tests

- **1.5-second recognition test:** show a normal-scale gameplay screenshot without nameplate/UI. Reviewers identify which figure is the boss.
- **Silhouette test:** black-fill the boss and normal enemies; the boss outline must remain distinguishable.
- **Thumbnail test:** shrink to the smallest approved target viewport; signature features must survive.
- **Telegraph test:** ask a player what the boss is about to do and which cells are unsafe.
- **Style test:** compare against the project's style bible; no HD-2D, painterly or unpixelated effect may slip in.
- **Audio test:** identify the boss entrance/action from its motif without relying on the image.
- **Accessibility test:** no essential telegraph depends on hue alone; provide shape, motion, text/icon or audio redundancy.

Automated checks can verify that fields exist and scale values are bounded. Only visual blind tests and playtests can establish recognition and pressure.

## 7. Optional technology evidence

Read the following example only if that engine/version has been approved. It does not choose the project stack or target platforms.

For Godot 4, `GPUParticles2D` is a 2D particle emitter configured through a process material or shader material; particle shaders are a GPU-particle feature. Treat these as implementation capabilities, not as a design mandate. Choose GPU/CPU particle paths against the project's compatibility renderer, device targets and performance budget.

- Godot Engine documentation: `GPUParticles2D` and 2D particle systems.
- Godot Engine documentation: particle shaders.
- Reference asset packs may help study layered character sheets, sprite scale and animation coverage, but never treat their art style or license as a substitute for this project's art bible and license audit.

