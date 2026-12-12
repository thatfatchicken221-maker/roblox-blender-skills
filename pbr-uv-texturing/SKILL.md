---
name: roblox-pbr-uv-texturing
description: Physically based material setup, UV layout, texture baking, and Roblox SurfaceAppearance map preparation for Blender assets.
---

# PBR Materials, UVs & Texturing for Roblox — V2

## Roblox PBR map set
Roblox SurfaceAppearance supports five PBR texture map types:
- ColorMap: RGB albedo/colour.
- NormalMap: RGB OpenGL tangent-space normal map.
- RoughnessMap: grayscale roughness.
- MetalnessMap: grayscale metalness.
- EmissiveMask: grayscale emissive mask.

Each map changes surface appearance, not mesh geometry. The normal map does not add thickness or collision.

## Material definition sheet
For each material region record:
- Physical material category.
- Base colour.
- Roughness range.
- Metalness value.
- Surface-scale detail.
- Whether each feature belongs in geometry, normal, colour, roughness, or metalness.

Typical starting behaviour:
- Glazed ceramic: non-metal, smooth-to-semi-smooth, broad clean reflections.
- Brushed stainless steel: metallic, directional micro-scratches, moderate roughness.
- Rubber: non-metal, high roughness.
- Clear glass: use a Roblox-supported transparency workflow appropriate to the asset; Blender transmission shaders do not directly guarantee an identical Studio result.
- Painted metal: metallic behaviour depends on the Roblox metalness workflow and how the coating is represented; avoid assigning metalness based only on the substrate.

Tune values against the reference and inspect them under more than one lighting environment.

## Blender shader setup
Use Principled BSDF as the base material system. Set Base Color, Roughness, and Metallic according to the material definition. Keep procedural nodes and advanced Blender-only effects out of the final transfer assumptions.

A material preview scene should include:
- Neutral key light.
- Broad fill light.
- Rim light to inspect contours.
- Neutral background.
- A turntable or several fixed camera angles.

Compare material identity before adding dramatic colour grading.

## UV layout workflow
1. Finalise the main geometry and decide seam locations.
2. Place seams on hidden surfaces, sharp corners, underside regions, or natural construction boundaries.
3. Unwrap each mesh.
4. Inspect UV stretch and distortion.
5. Maintain consistent texel density across surfaces of similar importance.
6. Pack islands inside the 0–1 UV square.
7. Leave padding between islands to prevent mipmap and filtering bleed.
8. Check curved glossy areas for visible seam lines.
9. Use one UV set per Roblox mesh component; Studio does not support multiple UV sets for SurfaceAppearance assets.
10. UV overlaps are allowed when the mirrored surfaces can share the same texture information without visible mismatch.

## Baking workflow
- Use high-to-low baking for fine surface detail when a normal map is more efficient than extra geometry.
- Confirm the low-poly mesh has correct smoothing and UVs before baking.
- Configure the bake cage and ray distance to prevent projection errors.
- Bake tangent-space normals in OpenGL convention for Roblox.
- Set normal, roughness, and metalness images to Non-Color data in Blender.
- Set albedo to the correct colour-data space.
- Keep lighting, ambient occlusion, and cast shadows out of the albedo unless the selected art style explicitly requires baked lighting.
- Inspect each map alone and on the final model.

## Texture size and file preparation
Roblox SurfaceAppearance texture maps support up to 1024×1024 pixels. General texture guidance uses approximate starting points such as 256 for small props, 512 for medium props, and 1024 for large hero assets. Choose resolution based on visible screen area and detail frequency.

Use consistent dimensions and names:
- Asset_Color.png
- Asset_Normal.png
- Asset_Roughness.png
- Asset_Metalness.png
- Asset_Emissive.png

Use RGB for colour and normal maps. Use grayscale for roughness, metalness, and emissive mask data. Keep map dimensions aligned.

## Python: material helper
~~~python
import bpy

def make_pbr_material(name, color, roughness, metallic=0.0):
    mat = bpy.data.materials.get(name)
    if mat is None:
        mat = bpy.data.materials.new(name)

    mat.use_nodes = True
    principled = next(
        (node for node in mat.node_tree.nodes
         if node.type == "BSDF_PRINCIPLED"),
        None
    )
    if principled is None:
        raise RuntimeError("Principled BSDF was not found")

    principled.inputs["Base Color"].default_value = (*color, 1.0)
    principled.inputs["Roughness"].default_value = max(0.0, min(1.0, roughness))
    principled.inputs["Metallic"].default_value = max(0.0, min(1.0, metallic))
    return mat
~~~

## Studio validation
After import, inspect each SurfaceAppearance assignment:
- Colour brightness and tint.
- Normal direction and seam visibility.
- Roughness response under multiple light angles.
- Metalness response on genuinely metallic areas.
- Texture resolution, UV padding, and filtering.
- Appearance at gameplay distance and more than one graphics quality level.

Blender and Studio can display PBR materials differently. Use Blender for material authoring and Studio as the final Roblox appearance check.

## Official references
- PBR textures: https://create.roblox.com/docs/art/modeling/surface-appearance
- Texture specifications: https://create.roblox.com/docs/art/modeling/texture-specifications
