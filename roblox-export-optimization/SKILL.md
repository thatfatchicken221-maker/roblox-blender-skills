---
name: roblox-export-optimization
description: Audit and export Blender assets for Roblox Studio, including mesh statistics, UVs, scene scale, FBX options, collision planning, and import acceptance. Use when preparing a prop, environment mesh, or supported rig for Studio.
---

# Roblox Export & Optimisation — V3.1

The Blender utilities are embedded in this Markdown skill so the Markdown-only importer retains them.

## Documented default workflow

For ordinary props, use FBX for broad 3D Importer support. Roblox's current Blender guidance specifies:
- Blender Scene Units: Unit System None; Rotation Degrees.
- FBX Apply Scalings: FBX Unit Scale.
- FBX Forward: Z Forward.
- FBX Up: Y Up.
- Studio Importer: World Forward Front; World Up Top; Scale Unit Stud.

Do not combine FBX Unit Scale with a separate 0.01 scale workaround. Choose one pipeline and validate with a known-size test object. Avatar items and character bodies have additional category-specific rules.

## Utility A — read-only export preflight

Select intended mesh objects and run this first. It checks evaluated triangle estimates (including modifiers), UV layers, material slots, and object scale. It does not modify the scene.

~~~python
import bpy

GENERAL_TRIANGLE_GUIDE = 20000

def evaluated_triangle_count(obj, depsgraph):
    evaluated = obj.evaluated_get(depsgraph)
    mesh = evaluated.to_mesh()
    try:
        return sum(
            max(0, len(poly.vertices) - 2)
            for poly in mesh.polygons
        )
    finally:
        evaluated.to_mesh_clear()

def main():
    meshes = [
        obj for obj in bpy.context.selected_objects
        if obj.type == "MESH"
    ]
    if not meshes:
        raise RuntimeError("Select the intended export mesh objects.")

    depsgraph = bpy.context.evaluated_depsgraph_get()
    for obj in meshes:
        triangles = evaluated_triangle_count(obj, depsgraph)
        material_names = [
            slot.material.name if slot.material else None
            for slot in obj.material_slots
        ]
        issues = []

        if triangles > GENERAL_TRIANGLE_GUIDE:
            issues.append("Over general 20k guidance; check category rules.")
        if len(obj.data.uv_layers) == 0:
            issues.append("No UV map.")
        if any(name is None for name in material_names):
            issues.append("At least one empty material slot.")
        if any(abs(value - 1.0) > 1e-4 for value in obj.scale):
            issues.append("Non-unit scale; review export transforms.")

        print({
            "object": obj.name,
            "evaluated_triangle_estimate": triangles,
            "dimensions": tuple(round(v, 4) for v in obj.dimensions),
            "scale": tuple(round(v, 4) for v in obj.scale),
            "uv_layer_count": len(obj.data.uv_layers),
            "materials": material_names,
            "issues": issues,
        })

    print("Preflight finished. This is not a Studio import test.")

main()
~~~

## Utility B — selected-object static FBX export

Save the .blend file first. Select only intended export objects. Change OUTPUT_NAME if needed. This writes to an exports folder beside the .blend file. It is configured for static assets, not animation export.

~~~python
import bpy
import os

OUTPUT_DIR = bpy.path.abspath("//exports")
OUTPUT_NAME = "roblox_asset.fbx"

def main():
    selected = list(bpy.context.selected_objects)
    if not selected:
        raise RuntimeError("Select the intended export objects.")
    if not bpy.data.filepath:
        raise RuntimeError("Save the .blend file before exporting.")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    filepath = os.path.join(OUTPUT_DIR, OUTPUT_NAME)

    result = bpy.ops.export_scene.fbx(
        filepath=filepath,
        use_selection=True,
        object_types={"MESH", "EMPTY", "ARMATURE"},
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
    print("FBX export written:", filepath)

main()
~~~

## Export preparation checklist

1. Save a versioned .blend source.
2. Select only intended export objects; exclude cameras, lights, reference boards, and staging meshes.
3. Review evaluated geometry, transforms, names, origins, modifiers, normals, UVs, and materials.
4. Apply the current triangle budget for the exact Roblox category. The 20,000 figure is general MeshPart guidance, not a universal avatar limit.
5. Use simple collision proxies for ordinary player contact; reserve detailed collision for gameplay that needs it.
6. Export with the documented FBX settings.
7. Import through Studio's 3D Importer and review warnings.
8. Verify size, orientation, hierarchy, textures, pivots, and collision in Play mode.

## Important limits

A successful FBX write does not prove correct Studio import. The preflight is a diagnostic aid, not an official Roblox validator. Inspect evaluated geometry and the actual Studio result. Plan material splits or texture maps intentionally.

See references/studio-import-checklist.md for Studio-side checks and troubleshooting.
