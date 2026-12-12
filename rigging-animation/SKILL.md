---
name: rigging-animation
description: Set up Blender mechanical pivots, inspect rigs and weights, and plan animation clips for Roblox Studio. Use for moving props, creatures, block characters, and assets intended for a defined Roblox rig.
---

# Rigging & Animation — V4.0

The code tools are embedded as Markdown so Markdown-only importers retain them. Mechanical pivots, generic skinned rigs, and standard Roblox character rigs are different pipelines; select the correct target before building.

## Choose the target first

- **Rigid mechanical prop:** separate lid, hinge, lever, wheel, or door objects with independent pivots.
- **Rigid/block character:** rigid parts and the intended Roblox joint structure.
- **Skinned custom character or creature:** armature, vertex groups, and deformations.
- **Animation for an existing Roblox rig:** use the actual target rig/template and naming/structure requirements.

A generic Blender armature is not automatically a compatible R6 or R15 character rig.

## Utility A — create mechanical pivots

Select the mesh parts that should rotate around a common hinge point. Move Blender's 3D Cursor to the intended pivot location, then run. The script creates one Empty per selected mesh and preserves each mesh's world transform. It changes the scene hierarchy; save a backup first.

~~~python
import bpy

def main():
    meshes = [
        obj for obj in bpy.context.selected_objects
        if obj.type == "MESH"
    ]
    if not meshes:
        raise RuntimeError("Select one or more moving mesh parts.")

    pivot_location = bpy.context.scene.cursor.location.copy()

    for mesh in meshes:
        original_world = mesh.matrix_world.copy()

        pivot = bpy.data.objects.new("PIVOT_" + mesh.name, None)
        pivot.empty_display_type = "CIRCLE"
        pivot.empty_display_size = 0.15
        pivot.location = pivot_location
        bpy.context.collection.objects.link(pivot)

        mesh.parent = pivot
        mesh.matrix_world = original_world
        print("Created", pivot.name, "for", mesh.name)

main()
~~~

## Utility B — read-only rig and weight audit

Select the armature and mesh objects to inspect. The report identifies unweighted vertices, vertex groups that do not match selected armature bones, and weight-sum ranges. This is a diagnostic aid, not an automatic weight repair tool.

~~~python
import bpy

def main():
    selected = list(bpy.context.selected_objects)
    armatures = [obj for obj in selected if obj.type == "ARMATURE"]
    meshes = [obj for obj in selected if obj.type == "MESH"]

    bone_names = {
        bone.name
        for armature in armatures
        for bone in armature.data.bones
    }

    for armature in armatures:
        print({
            "armature": armature.name,
            "bone_count": len(armature.data.bones),
            "bones": [bone.name for bone in armature.data.bones],
        })

    for mesh in meshes:
        group_names = {group.name for group in mesh.vertex_groups}
        unweighted = 0
        weight_sums = []

        for vertex in mesh.data.vertices:
            total = sum(
                assignment.weight for assignment in vertex.groups
            )
            if total <= 1e-6:
                unweighted += 1
            weight_sums.append(total)

        report = {
            "mesh": mesh.name,
            "vertex_count": len(mesh.data.vertices),
            "vertex_group_count": len(mesh.vertex_groups),
            "unweighted_vertices": unweighted,
            "weight_sum_min": min(weight_sums) if weight_sums else None,
            "weight_sum_max": max(weight_sums) if weight_sums else None,
            "armature_modifiers": [
                modifier.object.name if modifier.object else None
                for modifier in mesh.modifiers
                if modifier.type == "ARMATURE"
            ],
        }

        if armatures:
            report["groups_without_matching_bone"] = sorted(
                group_names - bone_names
            )
        else:
            report["groups_without_matching_bone"] = (
                "Select the intended armature to compare group names."
            )
        print(report)

main()
~~~

## Rigging workflow

1. Match the intended Roblox rig/template before adding bones.
2. Set scene scale, root, joint positions, bone roll, and local axes.
3. Bind the mesh; treat automatic weights as an initial result only.
4. Refine shoulders, elbows, wrists, hips, knees, neck, and other deformation zones.
5. Inspect extreme poses for collapsing, twisting, weight bleed, detached areas, and unintended stretching.
6. Keep rigid attachments separate from deforming surfaces.
7. Plan each action with purpose, frame range, frame rate, loop/one-shot state, root motion, and contact points.
8. Export a short test animation before a complete set.

## Roblox export and validation

For animated assets, select the intended mesh and armature, disable Add Leaf Bones, and configure Bake Animation and the required action range intentionally. Do not reuse the static-prop export settings blindly. After Studio import, verify hierarchy, joints/bones, deformation, clip duration, looping, root motion, and playback on the actual target rig/controller.

A Blender camera animation is not automatically a Roblox runtime cutscene. Runtime camera choreography, dialogue, VFX, audio, input, and gameplay logic generally require Studio-side implementation.

## Completion checklist

- Target rig/pipeline is identified.
- Mechanical pivots or bones align with the intended motion.
- Weight results have been checked in extreme poses.
- Animation range and timing are documented.
- Export contains only the intended rig, mesh, and actions.
- Studio import and playback have been tested on the target rig.

## V4.0 supporting reference library

Read the relevant guides below when the task reaches that stage. These are detailed working references, not a requirement to load every document for every asset.

- `rigging-and-animation-workflow.md`
- `target-rig-selection-and-hierarchy.md`
- `weight-painting-and-deformation-review.md`
- `mechanical-pivots-and-rigid-assembly.md`
- `animation-clip-design-and-export-validation.md`

**Production rule:** Do not claim an asset has passed a Blender audit, Roblox import, Studio playback, or performance test unless that check was actually run and its result was inspected.