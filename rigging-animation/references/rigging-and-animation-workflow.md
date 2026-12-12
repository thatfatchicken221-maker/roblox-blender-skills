# Rigging and animation workflow

## Identify the target first
Choose mechanical rigid parts, a rigid block character, a skinned custom character, or animation for an existing Roblox rig. Standard R6/R15 compatibility requires the expected target structure; a generic Blender armature is not automatically a Roblox character rig.

## Mechanical pivots
Set the 3D Cursor at the intended hinge/rotation axis, select the moving mesh parts, and run the mechanical pivot utility. Review the created Empty hierarchy and verify world transforms before animating. Test the entire motion arc for collisions and clearance.

## Skinned mesh checks
Inspect bone placement, rest pose, vertex group names, weight distribution, unweighted vertices, and extreme joint poses. Automatic weights are a starting point only. Keep rigid attachments separate where deformation is not desired.

## Animation export
Record target rig, action name, frame range, frame rate, loop state, root motion, and contact points. Select the intended mesh and armature. Disable leaf bones for the Roblox workflow; bake animation only for clips being exported. Test a short clip before exporting a full set.

## Studio acceptance
Verify imported hierarchy, rig structure, deformation, clip duration, loop behaviour, root motion, and playback on the intended Roblox rig/controller. Runtime cutscene cameras and gameplay orchestration generally require Studio-side scripting.