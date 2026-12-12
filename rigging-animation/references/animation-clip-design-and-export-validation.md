# Animation clip design and export validation

## Define the clip
Record target rig, clip name/purpose, start/end frame, frame rate, loop/one-shot behaviour, root motion, contact points, and whether the clip is for a prop, creature, or character.

Use the target rig's rest pose and joint structure. Do not build against a generic armature and assume it will transfer unchanged.

## Animation quality
Block key poses first. Check silhouette, timing, spacing, contact, and weight. Add in-between polish only after the action reads. For loops, compare first and final pose and check velocity continuity where needed.

## Export selection
Select only intended mesh, armature, and required objects. Disable Add Leaf Bones for the standard Roblox Blender workflow. Configure Bake Animation, action range, and exporter options intentionally. Do not use the static-prop preset for animation.

## General Roblox constraints
Roblox general rigging requirements include influence and transform conventions; avatar categories may impose further structure. Current general mesh guidance also notes one animation track per mesh/model export. Export multiple clips separately when required by the documented pipeline.

## Studio test
Verify hierarchy, rig structure, deformation in extreme poses, clip duration, loop behaviour, root movement, and playback on the intended rig/controller.

## Acceptance
Record exported file, target rig, clip range, Studio import result, playback result, and any runtime scripting still required. Camera choreography, gameplay triggers, dialogue, VFX, and audio are generally Studio-side systems, not automatically contained in a mesh animation.
