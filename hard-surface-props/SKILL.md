---
name: roblox-hard-surface-props
description: Use for hard-surface Roblox assets made in Blender, including appliances, furniture, machinery, doors, fixtures, vehicles, electronics and architectural details. Focuses on clean geometry, bevel quality and believable construction.
---

# Hard-Surface Props for Roblox

Build polished, production-ready hard-surface models with clean shapes and controlled complexity.

## Modelling approach

1. Break the object into logical components before modelling. Identify shells, panels, trim, supports, hinges, handles, fasteners and moving sections.
2. Establish real-world dimensions or a consistent scale estimate. Apply object transforms before beveling or export when appropriate.
3. Use clean base geometry and purposeful bevels to catch highlights. Bevel widths must match the object's physical scale; use more segments only on close-up curved edges.
4. Use weighted normals or an equivalent smoothing workflow where appropriate to keep broad flat surfaces visually clean.
5. Use booleans carefully. Clean up bevel pinching, non-manifold edges, internal faces and shading artifacts.
6. Model functional details as actual components when they affect silhouette, animation or interaction. Use texture detail for small surface features that do not need geometry.
7. Keep pivot points and origins useful for the intended Roblox interaction. Hinged pieces should pivot at their hinge; rotating parts should have correctly placed origins.

## Geometry standards

- Prefer clean, predictable topology over dense triangulated output.
- Avoid paper-thin surfaces where thickness is visible or needed for collision.
- Avoid coplanar overlapping faces, floating fragments, duplicate geometry and hidden internal surfaces.
- Keep bevels consistent and prevent bevel widths from colliding in tight corners.
- Use separate objects or meshes for parts that need different movement, materials or collision behaviour.
- Use smooth shading only where the surface is actually curved; keep hard edges visually hard.

## Visual review

Inspect silhouette, reflections, bevel transitions, object intersections and shading from several angles. Test the model under neutral lighting before adding dramatic lighting. A glossy material must not be used to disguise poor geometry.

## Roblox awareness

Build for real-time use. Use a simpler collision representation where detailed visual geometry is unnecessary. Do not assume Blender modifiers, shaders or procedural effects will transfer to Roblox. Apply or bake what must transfer, then verify the imported result in Studio.
