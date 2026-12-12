---
name: rigging-animation
description: Prepare mechanical pivots, character rigs, skin weights, and animation clips in Blender for Roblox import. Use when building moving props, creatures, R6/R15-related assets, or animation-ready meshes.
---

# Rigging & Animation

## Select the target pipeline first

Identify whether the deliverable is:
- A rigid mechanical prop with independent parts.
- A rigid/block character.
- A skinned character or creature.
- An animation clip intended for an existing Roblox rig.

Do not treat these as interchangeable. Use the actual target rig/template when a Roblox character pipeline is required. Blender bone naming and hierarchy alone do not guarantee compatibility with a standard Roblox R6/R15 character.

## Mechanical props

- Separate moving parts from static geometry.
- Place each pivot on the real hinge/rotation axis.
- Use an Empty or a suitable parent object as the pivot controller.
- Keep a stable root and descriptive hierarchy.
- Test the full movement arc for intersections and clearance.
- Align visual and collision components throughout the motion.

Run `scripts/create_mechanical_pivots.py` only after placing Blender's 3D Cursor at the intended hinge point and selecting the parts that should receive individual pivots. The script creates one Empty per selected mesh and preserves each mesh's world transform.

## Skinned rigs

1. Start from the intended Roblox rig/template where available.
2. Establish root, joint positions, bone roll, and local axes.
3. Bind the mesh; automatic weights are only an initial pass.
4. Refine weights at shoulders, elbows, wrists, hips, knees, neck, and other deformation zones.
5. Test extreme poses before polishing animation.
6. Inspect unweighted vertices, weight bleed, collapsing joints, twisting, detached parts, and unwanted stretching.

Run `scripts/rig_audit.py` to report selected armatures, selected mesh vertex groups, unweighted vertices, group names not found in the selected armature, and available actions. The audit is read-only.

## Animation planning

For each clip, record target rig, purpose, frame range, frame rate, loop/one-shot state, root motion, contact points, and key timing beats. Use clear silhouettes and stable contacts. Check foot sliding, joint pops, pivot shifts, and unintended scale changes.

Use separate actions for independent clips where practical. For FBX export, select the intended mesh and armature and configure animation baking for the required action/range. Static prop exports should keep Bake Animation disabled.

## Studio validation

After import, verify the hierarchy, bone/joint structure, skin deformation, clip duration, frame range, root motion, looping, and playback on the intended Roblox rig/controller. Mechanical prop pivots and runtime behaviour generally need Studio-side setup and testing.

A Blender camera animation is not automatically a Roblox runtime cutscene. Camera choreography, dialogue, input, VFX, audio, and gameplay sequencing usually need Studio-side implementation.

## Further resources

- `references/rigging-and-animation-workflow.md` — mechanical pivot planning, skinned rig checks, animation export, and Studio acceptance.
- `scripts/create_mechanical_pivots.py` — cursor-driven mechanical pivot Empty creation.
- `scripts/rig_audit.py` — read-only rig and weight report.

## Completion checklist

- Target rig/pipeline is identified.
- Pivots or bones are aligned to the intended motion.
- Mesh weights have been reviewed in extreme poses.
- Animation timing and range are documented.
- Export includes the intended mesh/armature/actions.
- Studio import and playback have been checked on the actual target rig.
