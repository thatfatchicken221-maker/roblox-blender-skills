---
name: pbr-uv-texturing
description: Create Blender PBR materials, UV layouts, and texture-bake outputs for Roblox SurfaceAppearance. Use when an asset needs realistic porcelain, metal, rubber, painted surfaces, normal detail, or authored texture maps.
---

# PBR, UVs & Texturing

## Material workflow

1. Define the real material category before choosing numeric values.
2. Build a clean Principled BSDF preview material.
3. Separate colour from lighting: albedo should not contain baked highlights or shadows unless the chosen art style deliberately requires them.
4. Tune roughness and metalness according to the material, then inspect under more than one lighting direction.
5. Use geometry for silhouette and large profile changes; use normal/roughness maps for fine-scale surface detail.
6. Keep material naming and map filenames predictable.

The script `scripts/create_starter_materials.py` creates editable preview materials for glazed ceramic, brushed metal, and rubber. Treat them as starting points, not final measured material values.

## UV workflow

1. Finalise major geometry and apply the intended modifier state before final UV work.
2. Put seams on hidden areas, sharp corners, or natural construction boundaries.
3. Unwrap and inspect stretch, distortion, island scale, and texel density.
4. Pack islands into the 0–1 UV square with padding for filtering and mipmaps.
5. Check curved glossy areas for visible seam lines.
6. Use one UV set per Roblox mesh component. Roblox Studio does not support multiple UV sets for SurfaceAppearance assets.
7. Run `scripts/audit_uvs.py` to report missing UV maps, multiple UV sets, and UV coordinates outside 0–1.

## Roblox SurfaceAppearance maps

Roblox currently documents five PBR map types: colour/albedo, tangent-space normal, roughness, metalness, and emissive mask. Roblox expects OpenGL tangent-space normal maps. Keep all maps aligned to the same dimensions.

The Creator Hub texture specification lists a 1024×1024 maximum for SurfaceAppearance texture-map spaces. General uploaded texture images have separate limits and recommendations; do not confuse those limits. Choose the smallest resolution that preserves detail at the expected on-screen size.

## Baking workflow

- Use high-to-low baking when fine detail is cheaper in a normal map than in geometry.
- Verify low-poly smoothing and UVs before baking.
- Set the bake cage/ray distance to avoid projection errors.
- Bake tangent-space normals in OpenGL convention for Roblox.
- Set normal, roughness, and metalness image data to Non-Color in Blender.
- Inspect each map independently and then on the final asset.
- Keep baked lighting and ambient occlusion out of albedo unless intentionally using a stylised, fixed-light workflow.

## Further resources

- `references/roblox-pbr-pipeline.md` — map conventions, colour/data handling, UV rules, resolution planning, and Studio verification.
- `scripts/create_starter_materials.py` — editable preview materials.
- `scripts/audit_uvs.py` — read-only UV checks.

## Completion checklist

- Material response is plausible under more than one light setup.
- Colour map contains surface colour rather than baked lighting.
- Normal map uses OpenGL tangent-space convention.
- UV islands fit the required 0–1 region with sufficient padding.
- SurfaceAppearance maps share matching dimensions.
- The imported Studio result has been inspected; Blender preview alone is not final validation.
