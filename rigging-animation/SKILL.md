---
name: roblox-blender-rigging-animation
description: Rigging and animation workflow for Roblox characters, rigid block characters, creatures, and mechanical Blender props, including pivots, skinning, animation export, and Studio validation.
---

# Roblox Rigging & Animation — V2

## Target selection
Identify the target asset type before rig construction:
- Standard Roblox R6 character.
- Standard Roblox R15 character.
- Custom skinned or bone-driven character.
- Rigid block character.
- Mechanical prop with moving parts.
- Creature with deforming mesh.

Use the actual target rig or a matching Roblox template when available. R6, R15, and custom rigs have different structural expectations.

## Rigid versus deforming
### Rigid mechanical props
Use separate objects and pivots for lids, doors, levers, wheels, knobs, drawers, and panels. Parent moving parts to a clear root. Place each origin on the intended hinge or rotation axis.

### Block-style characters
Use rigid part construction for classic blocky proportions when deformation is not needed. Use the target Roblox character structure and joints for the intended animation workflow.

### Skinned characters and creatures
Use an armature when the mesh needs deformation. Align bones to anatomical joints and expected motion. Keep the hierarchy compact and the bone naming consistent with the target pipeline.

## Rigging sequence
1. Finalise the major mesh forms and scene scale.
2. Place the root and main joints.
3. Establish bone roll and local axes consistently.
4. Create the parent hierarchy.
5. Bind the mesh using automatic weights only as an initial pass where appropriate.
6. Refine weights around shoulders, elbows, wrists, hips, knees, neck, and other deformation zones.
7. Test extreme joint angles before animation.
8. Inspect weight bleed, collapsing, twisting, detached regions, and unwanted stretching.
9. Separate rigid attachments from deforming surfaces.
10. Save a rig-only test file before final animation.

## Mechanical pivot setup
- Position the object origin at the hinge axis.
- Orient the local rotation axis to the mechanical motion.
- Parent the part to a stable prop root.
- Test the full motion range with a driver or keyed rotation.
- Check clearances against the body and nearby parts.
- Keep visual geometry and collision components aligned during motion.

## Animation planning
For each action record:
- Purpose and target rig.
- Start pose and end pose.
- Frame range and frame rate.
- Looping or one-shot behaviour.
- Root movement or in-place movement.
- Main timing beats: anticipation, action, follow-through, settle.
- Required moving parts and constraints.

Build readable motion with clear silhouettes. Keep contact points stable, avoid foot sliding, joint pops, unwanted scale changes, and abrupt pivot shifts. Use separate clips for independent actions when that makes Studio playback easier.

## Cutscene separation
Character and prop animation can be authored in Blender. Roblox cutscene cameras, dialogue, player input, VFX, audio events, and respawn logic are generally orchestrated in Studio scripts. A Blender camera animation is not automatically a Roblox camera cutscene.

## FBX rig/animation export
For animated assets:
- Select the intended mesh and armature objects.
- Use FBX and include the armature hierarchy.
- Disable Add Leaf Bones for Roblox workflows.
- Enable animation baking only when animation data is part of the export.
- Check the intended action/NLA range and frame sampling.
- Keep the rig rest pose and transforms consistent.
- Export a short test clip before the full animation set.

Blender exporter settings can vary by version. Inspect the installed FBX exporter properties and check the test import before final delivery.

## Studio testing
Use Studio's Importer for the exported model and animation data. Inspect:
- Imported hierarchy and bone structure.
- Rig type and joint placement.
- Skin deformation at extreme poses.
- Animation clip length and frame range.
- Root motion and loop behaviour.
- Playback on the intended rig and controller.
- Mechanical pivot alignment and collision interaction.

## Common debugging
- Wrong orientation: inspect Blender Z-up and Studio Y-up axis settings.
- Wrong scale: inspect scene scale, FBX unit scale, and Studio Scale Unit.
- Missing animation: inspect selected armature, actions/NLA range, bake-animation option, and importer settings.
- Detached rigid parts: inspect parenting, joint setup, and origins.
- Deformation collapse: inspect bone placement, weights, rest pose, and transforms.
- Cutscene camera not playing: implement camera choreography in Studio scripts.

## Deliverables
Provide the .blend source, export file, named animation clips, rig hierarchy overview, and a brief validation sheet describing tested poses, animation ranges, and Studio import status.

## Official references
- Roblox rig a simple mesh: https://create.roblox.com/docs/art/modeling/rig-a-simple-mesh
- Roblox Importer: https://create.roblox.com/docs/studio/importer
- Roblox Blender workflow: https://create.roblox.com/docs/art/blender
