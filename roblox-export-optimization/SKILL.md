---
name: roblox-export-optimization
description: Prepare Blender meshes for Roblox Studio with reliable scale, pivots, geometry budgets, collision planning, FBX export, Studio import checks, and release handoff. Use for static props and environment assets; identify special avatar or rigged categories before choosing settings.
---

# Roblox Export Optimization — V4.0

## Mission

Deliver a clean, predictable asset from Blender into Roblox Studio. Optimize for correct dimensions, orientation, hierarchy, materials, collision, and maintainability—not merely a successful FBX file.

This skill covers ordinary static props and environment meshes by default. If the asset is a rigid accessory, layered accessory, avatar body, skinned character, or animated rig, stop and use the matching category-specific Roblox requirements and the rigging-animation skill. Do not apply the static export preset blindly.

## Required workflow

### 1. Classify the deliverable

Record whether the asset is:
- one static mesh;
- a multi-part static Model;
- a moving assembly with separate pivots;
- a skinned or animated rig;
- an avatar/accessory category with special requirements.

Confirm target dimensions, intended pivot, material/texture delivery, collision needs, and whether object hierarchy must be preserved. Ask only for missing information that changes export settings.

### 2. Protect the source and clean the scene

1. Save a versioned `.blend` file before destructive cleanup or export.
2. Keep an editable source collection separate from the export collection.
3. Exclude cameras, lights, reference images, staging geometry, unused duplicates, and hidden helper objects unless explicitly required.
4. Give export objects stable, descriptive names. Remove accidental duplicate meshes and empty material slots.
5. Inspect modifiers and decide which must be applied. Do not apply modifiers blindly to rigs, shape keys, or workflows that need procedural editability.
6. Confirm normals, UV maps, material assignments, and image paths.

### 3. Validate geometry and budgets

For ordinary general meshes, Roblox's current general specification says:
- each individual mesh must not exceed 20,000 triangles;
- geometry must be watertight, without exposed holes or backfaces;
- use quads where possible;
- meshes must have volume and cannot be zero-thickness.

Avatar categories have separate requirements and may have lower budgets. Treat 20,000 as a per-mesh general ceiling, not a target and not a universal avatar budget. Leave a sensible margin for later edits and inspect evaluated geometry after modifiers.

Use the read-only preflight below as a first-pass report. It does not prove that topology, normals, collision, or Studio import are valid.

### 4. Set one consistent scale and axis pipeline

For the documented Blender-to-Studio workflow:
- Blender Scene Units: Unit System **None**; Rotation **Degrees**.
- Blender FBX export: Apply Scaling **FBX Unit Scale**, Forward **Z Forward**, Up **Y Up**.
- Keep other scaling values at their defaults unless a documented project-specific pipeline requires otherwise.
- Studio Importer: World Forward **Front**, World Up **Top**, Scale Unit **Stud**.
- Enable **Insert Using Scene Position** when the asset should retain its Blender scene placement.

Do not stack multiple scale workarounds. Roblox documents alternative FBX scale methods, but this pack uses FBX Unit Scale as its default. Prove the pipeline with a known-size test object before bulk export.

### 5. Set origins and pivots intentionally

Choose an origin that supports the asset's use:
- static prop: base or meaningful placement point;
- door or hinge: hinge axis;
- wheel or rotating part: rotation centre;
- multi-part moving object: one intentional pivot per moving part;
- rig: root and hierarchy required by the target rig.

Check parent transforms, non-uniform or negative scale, object rotations, and offsets between visible geometry and pivots. Applying transforms is not automatically safe for every rig or modifier stack.

### 6. Plan collision separately from visual geometry

Use a visual mesh for appearance and a simpler collision representation when practical. Remove tiny decorative details from collision unless gameplay depends on them. Preserve walkable surfaces, openings, and moving clearances. Select and test the appropriate Studio MeshPart CollisionFidelity; Blender proxy geometry does not automatically configure the Studio property.

### 7. Export the correct format and selection

For ordinary static assets, use FBX with:
- Include: **Limit to Selected Objects**;
- Transform: **FBX Unit Scale**, **Z Forward**, **Y Up**;
- Path Mode: **Copy** and Embed Textures when appropriate;
- Add Leaf Bones: disabled;
- Bake Animation: disabled for static assets.

Blender and Roblox interfaces can change. Verify the actual exporter fields against the current Creator Hub guide. Use the static export utility below only for selected static mesh objects. For animated exports, use the rigging-animation workflow and category-specific settings.

### 8. Import into Studio and prove acceptance

Use Studio's 3D Importer preview. Check dimensions, orientation, placement, hierarchy, materials, warnings, pivots, and collision. Then test the asset in a real place, including Play mode for collision or moving parts. An FBX file being written successfully is not an import test.

Follow the consolidated Studio validation and troubleshooting guide:
`references/studio-import-troubleshooting-and-acceptance.md`.

### 9. Record a useful handoff

Record:
- asset name and version;
- Blender version and export format;
- target category and expected dimensions;
- export preset and Studio import settings;
- mesh/triangle counts and collision approach;
- texture files or embedded-texture status;
- Studio test result and unresolved warnings;
- known limitations and source `.blend` location.

Never label an asset “Studio tested” unless it has actually been imported and checked in Studio.

---

## Utility A — read-only selected-mesh preflight

Select the intended mesh objects and run this in Blender's Text Editor. It reports evaluated triangle estimates (including the current modifier result), dimensions, object scale, UV layers, and material slots. It does not change the scene or export files.

```python
import bpy

GENERAL_MESH_TRIANGLE_LIMIT = 20_000

def evaluated_triangle_count(obj, depsgraph):
    evaluated = obj.evaluated_get(depsgraph)
    mesh = evaluated.to_mesh()
    try:
        return sum(max(0, len(poly.vertices) - 2) for poly in mesh.polygons)
    finally:
        evaluated.to_mesh_clear()

def main():
    meshes = [
        obj for obj in bpy.context.selected_objects
        if obj.type == "MESH"
    ]
    if not meshes:
        raise RuntimeError("Select at least one intended mesh object.")

    depsgraph = bpy.context.evaluated_depsgraph_get()
    for obj in meshes:
        triangle_count = evaluated_triangle_count(obj, depsgraph)
        material_names = [
            slot.material.name if slot.material else None
            for slot in obj.material_slots
        ]
        issues = []

        if triangle_count > GENERAL_MESH_TRIANGLE_LIMIT:
            issues.append("Above the general per-mesh 20,000-triangle ceiling; reduce or verify category rules.")
        if not obj.data.uv_layers:
            issues.append("No UV map found.")
        if any(name is None for name in material_names):
            issues.append("At least one empty material slot.")
        if any(abs(value - 1.0) > 1e-4 for value in obj.scale):
            issues.append("Non-unit object scale; review transforms and export pipeline.")
        if not obj.data.polygons:
            issues.append("Mesh has no polygons.")

        print({
            "object": obj.name,
            "evaluated_triangle_estimate": triangle_count,
            "dimensions": tuple(round(v, 4) for v in obj.dimensions),
            "scale": tuple(round(v, 4) for v in obj.scale),
            "uv_layer_count": len(obj.data.uv_layers),
            "materials": material_names,
            "issues": issues,
        })

    print("Preflight complete. Inspect topology and validate the actual Studio import separately.")

main()
```

## Utility B — selected static-mesh FBX export

Save the `.blend` file first. Select only intended static mesh objects. Change `OUTPUT_NAME` before running. This writes an FBX into an `exports` folder beside the saved project. It is deliberately static-only: it does not export armatures or animation.

```python
import bpy
import os

OUTPUT_DIR = bpy.path.abspath("//exports")
OUTPUT_NAME = "roblox_static_asset.fbx"

def main():
    if not bpy.data.filepath:
        raise RuntimeError("Save the .blend file before exporting.")

    selected_meshes = [
        obj for obj in bpy.context.selected_objects
        if obj.type == "MESH"
    ]
    if not selected_meshes:
        raise RuntimeError("Select at least one static mesh object.")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    filepath = os.path.join(OUTPUT_DIR, OUTPUT_NAME)

    result = bpy.ops.export_scene.fbx(
        filepath=filepath,
        use_selection=True,
        object_types={"MESH"},
        apply_scale_options="FBX_SCALE_UNITS",
        axis_forward="Z",
        axis_up="Y",
        path_mode="COPY",
        embed_textures=True,
        add_leaf_bones=False,
        bake_anim=False,
    )

    if "FINISHED" not in result:
        raise RuntimeError("Blender did not report a completed FBX export.")

    if not os.path.isfile(filepath) or os.path.getsize(filepath) == 0:
        raise RuntimeError("Export did not produce a non-empty FBX file.")

    print("Static FBX written:", filepath)

main()
```

## Non-negotiable quality gates

- Never use a static preset for an animated or specialised avatar asset without checking its separate export specification.
- Never treat the preflight report as proof that the mesh is watertight or valid.
- Never silently decimate a mesh just to meet a budget; preserve silhouette and test the result.
- Never stack unrelated scale workarounds.
- Never claim Studio acceptance without a real Studio import and relevant Play-mode checks.
- Preserve the editable Blender source and report any unresolved defects.
