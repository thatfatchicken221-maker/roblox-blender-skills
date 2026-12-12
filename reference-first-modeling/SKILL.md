---
name: reference-first-modeling
description: Analyse user references, derive proportions, block out accurate forms, compare camera views, and build reference-matched Roblox assets in Blender. Use for any model based on screenshots, photos, drawings, or product references.
---

# Reference-First Modelling — V4.0

This skill is a self-contained Markdown workflow. Its Python utility is included below as a fenced code block so Markdown-only skill importers retain it.

## Core production standard

Treat the reference as the design source, not loose inspiration. Preserve the identifying silhouette, proportions, part boundaries, negative spaces, material regions, and functional details. Do not invent visible details that contradict the reference.

## 9-stage workflow

1. **Reference inventory.** Identify the exact product/version or design variant. Separate primary accuracy references from mood/style references. Prefer front, side, rear, top, and three-quarter views of the same variant.
2. **Evidence extraction.** Record overall width/height/depth ratios, openings, rim and wall thickness, panel boundaries, seams, fasteners, material changes, and moving parts. Label every measurement as observed, inferred, or unknown.
3. **Scale anchor.** Choose one trustworthy dimension or a Roblox character proxy. Maintain a consistent Blender-to-stud scale. For a Roblox-oriented Blender scene use Scene Units: Unit System None and Rotation Degrees, as described in the Creator Hub guide.
4. **Proportion worksheet.** List major components, approximate dimensions, centre positions, opening sizes, pivot axes, material regions, and confidence level.
5. **Blockout.** Match bounding proportions and negative spaces first. Use simple forms; do not bevel or add micro-detail yet.
6. **Orthographic matching.** Compare front, side, and top views. Correct silhouette, component alignment, opening shape, and curvature before detail.
7. **Production geometry.** Choose mesh loops, curves, Boolean cutters, Solidify, or separate objects according to the feature. Keep important surfaces editable while proportions are changing.
8. **Look-dev comparison.** Use neutral lighting and repeatable camera framing. Review close-up, three-quarter, and gameplay-distance views beside a Roblox scale proxy.
9. **Handoff.** Save the .blend source, reference images, preview angles, proportion worksheet, hierarchy, materials, pivots, and unresolved assumptions.

## Modelling decision rules

- Geometry is for silhouette, thickness, openings, large profile transitions, cast shadows, and parts that move.
- Texture maps are for colour variation, fine scratches, pores, and detail too small to justify geometry.
- Keep hidden construction simple unless it affects shadow, collision, or interaction.
- Keep repeated components linked or instanced where practical.
- Put seams on hidden surfaces, hard corners, or natural construction boundaries.
- For one-view references, infer the unseen depth cautiously and label it as an estimate.
- Never claim reference accuracy without checking at least the key orthographic views.

## Self-contained review-camera utility

Use this only after selecting the asset mesh objects in Blender. It creates four cameras in a REVIEW_CAMERAS collection. It does not change mesh geometry, materials, or object transforms. Adjust REVIEW_MARGIN for framing.

~~~python
import bpy
from mathutils import Vector

REVIEW_MARGIN = 1.8

def world_bounds(objects):
    points = [
        obj.matrix_world @ Vector(corner)
        for obj in objects
        for corner in obj.bound_box
    ]
    if not points:
        raise RuntimeError("Select at least one mesh object.")
    minimum = Vector(tuple(min(p[i] for p in points) for i in range(3)))
    maximum = Vector(tuple(max(p[i] for p in points) for i in range(3)))
    return minimum, maximum

def point_camera_at(camera, target):
    direction = target - camera.location
    camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()

def main():
    meshes = [
        obj for obj in bpy.context.selected_objects
        if obj.type == "MESH"
    ]
    if not meshes:
        raise RuntimeError("Select the asset mesh objects first.")

    minimum, maximum = world_bounds(meshes)
    center = (minimum + maximum) * 0.5
    diagonal = max((maximum - minimum).length, 0.1)

    collection = bpy.data.collections.get("REVIEW_CAMERAS")
    if collection is None:
        collection = bpy.data.collections.new("REVIEW_CAMERAS")
        bpy.context.scene.collection.children.link(collection)

    views = [
        ("REVIEW_Front", Vector((0, -1, 0)), "ORTHO"),
        ("REVIEW_Side", Vector((1, 0, 0)), "ORTHO"),
        ("REVIEW_Top", Vector((0, 0, 1)), "ORTHO"),
        ("REVIEW_ThreeQuarter", Vector((1, -1, 0.8)).normalized(), "PERSP"),
    ]

    for name, direction, camera_type in views:
        camera_obj = bpy.data.objects.get(name)
        if camera_obj is None or camera_obj.type != "CAMERA":
            camera_data = bpy.data.cameras.new(name + "_Data")
            camera_obj = bpy.data.objects.new(name, camera_data)
        if collection not in camera_obj.users_collection:
            for old_collection in list(camera_obj.users_collection):
                old_collection.objects.unlink(camera_obj)
            collection.objects.link(camera_obj)

        camera_obj.data.type = camera_type
        camera_obj.data.lens = 50
        if camera_type == "ORTHO":
            camera_obj.data.ortho_scale = diagonal * REVIEW_MARGIN

        camera_obj.location = center + direction * diagonal * 2.2
        point_camera_at(camera_obj, center)

    print("Created review cameras in REVIEW_CAMERAS. Select a camera and render a review view.")

main()
~~~

## Output checklist

- Proportion worksheet with observed/inferred/unknown labels.
- Main silhouette and negative spaces match the references.
- Key orthographic views have been compared.
- Materials and moving components are separated logically.
- Model is readable at the intended Roblox camera distance.
- The final .blend and preview renders are saved.
- Assumptions are written down instead of silently guessed.

## V4.0 supporting reference library

Read the relevant guides below when the task reaches that stage. These are detailed working references, not a requirement to load every document for every asset.

- `reference-analysis-workflow.md`
- `multi-view-reference-and-perspective-correction.md`
- `measurement-scale-and-proportion-workbook.md`
- `blockout-and-iteration-gates.md`
- `blender-scene-organization-and-review.md`

**Production rule:** Do not claim an asset has passed a Blender audit, Roblox import, Studio playback, or performance test unless that check was actually run and its result was inspected.