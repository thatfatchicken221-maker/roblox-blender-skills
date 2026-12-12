---
name: roblox-pbr-uv-texturing
description: Use when unwrapping, texturing, baking or creating realistic materials for Blender assets intended for Roblox Studio. Covers UV layout, texture consistency and Roblox-compatible material delivery.
---

# PBR Materials, UVs and Texturing for Roblox

Create materials that communicate the correct real-world substance under Roblox lighting.

## Material workflow

1. Identify each physical material from the references: ceramic, painted metal, stainless steel, rubber, glass, wood, fabric, stone or plastic.
2. Set believable base colour and roughness. Do not make every surface equally glossy.
3. Separate materials by physical behaviour and by what can be represented efficiently in Roblox.
4. UV unwrap deliberately. Avoid stretched islands, accidental overlaps, inconsistent texel density and unnecessary seams in visible areas.
5. Use trim sheets, atlases or shared materials when several pieces can share the same texture set.
6. Bake high-detail information only when it improves the real-time asset. Keep baked lighting and strong ambient shadows out of the base-colour texture.
7. Make texture resolution proportional to screen size and importance. Do not waste large textures on tiny or distant pieces.

## Texture quality rules

- Keep base colour, roughness and normal information clean and logically separated where the target workflow supports them.
- Use normal maps for small surface detail rather than adding unnecessary geometry.
- Avoid blurry, smeared, stretched or obviously tiled textures.
- Keep dirt, fingerprints, water spots, scratches and wear subtle and physically plausible. Apply them where use, gravity, contact or water would cause them.
- Do not add random grunge to make a weak model appear realistic.
- Avoid text, logos and decals unless they are requested or clearly present in the reference.

## Roblox compatibility

Use material maps and SurfaceAppearance properties that Roblox actually supports. Do not assume every Blender node, shader effect, procedural texture or transparency mode will transfer. Bake or convert unsupported effects into suitable textures when appropriate. Check the current Roblox import workflow rather than guessing at feature support.

## Validation

Preview the asset with neutral lighting and again in Roblox Studio. Check colour shifts, roughness response, normal direction, seams, texture resolution and transparency. Correct the source files and re-export if the imported result differs materially from the Blender preview.
