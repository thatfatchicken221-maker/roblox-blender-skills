---
name: roblox-blender-export-optimization
description: Use before delivering any Blender-made model to Roblox Studio. Prepares scale, transforms, origins, meshes, materials, collision and export settings, then checks the imported asset.
---

# Roblox Asset Export and Optimization

Treat export as part of modelling, not an afterthought. The delivered asset must look right and remain practical in a real-time Roblox experience.

## Before export

1. Confirm the target is a static prop, modular environment piece, skinned character or animated rig.
2. Confirm dimensions and scale against Roblox character size and the intended use in the game.
3. Apply transforms where appropriate. Set origins and pivots for placement or animation.
4. Remove hidden geometry, duplicate objects, unused materials, loose vertices and unnecessary modifiers.
5. Check normals, smoothing, triangulation and non-manifold geometry. Fix shading problems before export.
6. Split the model into meaningful pieces when that improves animation, material assignment, streaming, collision or editing. Avoid excessive fragmentation.
7. Use efficient materials and texture sizes. Share meshes and textures for repeated assets where appropriate.
8. Create simple collision geometry when the visual mesh is too complex or awkward for reliable gameplay collision.

## Export

- Use the file format and settings supported by the connected Ropilot/Blender-to-Studio workflow. Do not invent a tool command or claim an import is complete without confirmation.
- Preserve intended scale, orientation, pivots, material assignments and texture files.
- Keep an editable .blend source alongside the export when the workflow allows it.
- Use clear, stable object and file names. Avoid spaces or random suffixes in internal asset identifiers.

## Roblox performance

- Spend geometry on the silhouette and visible form, not invisible flat surfaces.
- Keep texture memory, material count, mesh count and collision complexity proportionate to how often and how closely the asset is seen.
- Reuse assets and material sets for repeated objects.
- Use Level of Detail or simpler variants when the experience and available workflow call for it.
- Check current Roblox limits and import behaviour for the specific asset type rather than relying on outdated fixed limits.

## Final verification

Import the asset into Roblox Studio and inspect it at player eye level. Check scale, orientation, origin, collisions, material appearance, texture loading, normals, seams and visual performance. If anything changed during import, fix the Blender source and export again. Report only checks actually completed.
