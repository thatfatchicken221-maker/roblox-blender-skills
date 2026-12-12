---
name: roblox-blender-rigging-animation
description: Use when creating or editing Roblox character rigs, prop mechanisms, creatures, or animation in Blender for Roblox Studio. Focuses on predictable pivots, clean deformation and verified animation export.
---

# Blender Rigging and Animation for Roblox

Create rigs and animations that are clean, readable and compatible with the target Roblox experience.

## Confirm the target first

- Identify whether the asset is a Roblox character, creature, prop or mechanical object.
- Confirm the required rig type and skeleton. Do not silently change between R6, R15 or a custom rig.
- Confirm whether animation is intended for Roblox playback, a cutscene, an NPC, or a mechanical interaction.
- Confirm which parts must remain rigid and which parts need deformation.

## Rigging workflow

1. Build the final mesh and apply its intended scale before rigging.
2. Place the armature and joints at sensible anatomical or mechanical pivots.
3. Use a simple hierarchy that is easy to understand and export.
4. Weight-paint deforming meshes carefully. Avoid collapsing joints, unwanted stretching and weight bleed.
5. Keep rigid prop parts rigid; parent or constrain them instead of unnecessarily deforming them.
6. Test extreme poses and the full intended range of motion before animating.

## Animation workflow

- Use clear anticipation, action and follow-through where appropriate.
- Keep timing readable at normal Roblox gameplay speed.
- Avoid foot sliding, sudden snapping, joint pops and inconsistent pivots.
- Separate idle, walk, action and transition clips when the experience needs them.
- For cutscenes, coordinate camera timing, character animation and event timing, but keep gameplay logic separate from the animation asset.
- Do not add unnecessary animation tracks or excessive keyframes.

## Export and verification

Export using the format and rig workflow supported by the connected Roblox pipeline. Preserve the target skeleton and naming expected by the game. Import into Studio and test the animation on the intended rig. Verify joint alignment, playback length, loop behaviour and movement in the actual game camera. Never claim the animation is Roblox-ready until it has been imported and tested.
