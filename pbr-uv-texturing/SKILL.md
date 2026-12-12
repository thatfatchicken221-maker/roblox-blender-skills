---
name: pbr-uv-texturing
description: Create physically based Blender materials, UV layouts, and texture-bake workflows for Roblox SurfaceAppearance. Use for ceramic, metal, rubber, painted surfaces, normal detail, and game-ready texture maps.
---

# PBR, UVs & Texturing — V4.0

This Markdown-only skill includes the reusable Python snippets directly. The scripts create editable materials and run read-only UV checks; they do not upload maps to Roblox.

## Material reasoning

Start from the physical material, not a desired adjective like "realistic".

- Glazed ceramic: non-metal; smooth but not necessarily mirror-perfect; broad readable highlights.
- Bare stainless steel: metallic response; roughness and directional brushing depend on finish.
- Rubber: non-metal; generally higher roughness.
- Painted metal: the visible paint layer is not automatically treated as bare metal. Tune metalness according to how the surface should render.
- Glass: Blender transmission does not guarantee identical transparency in Studio; use the Roblox-supported transparency workflow.

Use Principled BSDF for authoring. Preview under at least two light directions and a neutral environment before dramatic colour grading.

## Utility A — create three editable starter materials

Run in Blender's Text Editor. These are visual starting points, not measured physical values. They create or update materials with stable names.

~~~python
import bpy

PRESETS = {
    "SKILL_GlazedCeramic": {
        "color": (0.88, 0.90, 0.92, 1.0),
        "roughness": 0.18,
        "metallic": 0.0,
    },
    "SKILL_BrushedMetal": {
        "color": (0.55, 0.58, 0.62, 1.0),
        "roughness": 0.32,
        "metallic": 1.0,
    },
    "SKILL_Rubber": {
        "color": (0.035, 0.04, 0.045, 1.0),
        "roughness": 0.82,
        "metallic": 0.0,
    },
}

def main():
    for name, settings in PRESETS.items():
        material = bpy.data.materials.get(name)
        if material is None:
            material = bpy.data.materials.new(name)

        material.use_nodes = True
        shader = next(
            (
                node for node in material.node_tree.nodes
                if node.type == "BSDF_PRINCIPLED"
            ),
            None,
        )
        if shader is None:
            raise RuntimeError("Principled BSDF missing in " + name)

        shader.inputs["Base Color"].default_value = settings["color"]
        shader.inputs["Roughness"].default_value = settings["roughness"]
        shader.inputs["Metallic"].default_value = settings["metallic"]
        print("Created/updated material:", name)

main()
~~~

## Utility B — read-only UV audit

Select mesh objects and run this in Blender. It reports UV layer count and checks the first UV set against the 0–1 tile used by Roblox. It does not unwrap, move, or repack UVs.

~~~python
import bpy

def main():
    meshes = [
        obj for obj in bpy.context.selected_objects
        if obj.type == "MESH"
    ]
    if not meshes:
        raise RuntimeError("Select mesh objects to audit.")

    for obj in meshes:
        layers = list(obj.data.uv_layers)
        if not layers:
            print({
                "object": obj.name,
                "status": "MISSING UV MAP",
                "uv_layer_count": 0,
            })
            continue

        uv_data = layers[0].data
        outside = 0
        min_u = min_v = float("inf")
        max_u = max_v = float("-inf")

        for item in uv_data:
            u = float(item.uv.x)
            v = float(item.uv.y)
            min_u, min_v = min(min_u, u), min(min_v, v)
            max_u, max_v = max(max_u, u), max(max_v, v)
            if u < 0.0 or u > 1.0 or v < 0.0 or v > 1.0:
                outside += 1

        print({
            "object": obj.name,
            "uv_layer_count": len(layers),
            "checked_uv_layer": layers[0].name,
            "loops_outside_0_1": outside,
            "uv_bounds": (min_u, min_v, max_u, max_v),
            "note": "Check whether UV overlap is intentional.",
        })

main()
~~~

## Roblox SurfaceAppearance map rules

Roblox documents these map types: colour/albedo, tangent-space normal, roughness, metalness, and emissive mask. Use OpenGL tangent-space normal maps. UV coordinates must be within the 0–1 space, and Studio supports a single UV set per component. Creator Hub currently specifies up to 1024×1024 pixel spaces for these texture maps. Check the current texture specifications for file encoding and category-specific limits before final export.

- Albedo: RGB colour data; avoid baking highlights/shadows into it unless the chosen style intentionally uses baked lighting.
- Normal: RGB OpenGL tangent-space data.
- Roughness: grayscale data.
- Metalness: grayscale data.
- Emissive mask: grayscale data.
- Normal, roughness, metalness, and mask images should be treated as Non-Color data in Blender.

## UV and baking workflow

1. Finalise the model and modifier state.
2. Place seams on hidden areas, sharp corners, or natural construction boundaries.
3. Unwrap and inspect stretch, distortion, texel density, and island padding.
4. Keep the required UV set within 0–1.
5. Use high-to-low baking when details are cheaper in maps than geometry.
6. Check the low-poly smoothing, cage, ray distance, and bake projection.
7. Inspect each map on its own and on the final material.
8. Import to Studio and inspect material response under actual Roblox lighting.

## Completion checklist

- Material values reflect the visible surface, not just the hidden substrate.
- UVs have sensible density and padding.
- UVs are in 0–1 with only intentional overlaps.
- Normal maps use OpenGL tangent-space convention.
- Data maps are not accidentally colour-managed as albedo.
- Studio import has been checked; Blender preview alone is not final validation.

## V4.0 supporting reference library

Read the relevant guides below when the task reaches that stage. These are detailed working references, not a requirement to load every document for every asset.

- `roblox-pbr-pipeline.md`
- `uv-layout-texel-density-and-seam-planning.md`
- `bake-workflow-and-artifact-diagnosis.md`
- `pbr-material-authoring-and-map-conventions.md`
- `texture-budget-and-studio-validation.md`

**Production rule:** Do not claim an asset has passed a Blender audit, Roblox import, Studio playback, or performance test unless that check was actually run and its result was inspected.