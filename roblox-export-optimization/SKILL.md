---
name: roblox-export-optimization
description: Prepare, audit, and export Blender assets for Roblox Studio, including scale, FBX settings, textures, triangle budgets, collisions, and import validation. Use when handing off a finished Blender prop, environment mesh, or supported rig to Roblox.
---

# Roblox Export & Optimisation

## Choose the right interchange format

Roblox Studio's 3D Importer supports FBX, glTF, and OBJ. Current Creator Hub guidance recommends FBX to access the broadest set of Studio import features, especially when rigs, skinning, or animation data are involved. FBX and glTF support hierarchies and PBR textures; their imported Explorer hierarchies can differ. OBJ is better suited to simpler static geometry.

## Scene scale and axes

For a Roblox-oriented Blender scene, Creator Hub recommends Scene Units: Unit System **None**, Rotation **Degrees**. Keep the model at a consistent stud scale and document the chosen scale anchor.

Blender is Z-up while Studio is Y-up. For the documented Blender-to-Studio workflow use:
- FBX Apply Scalings: **FBX Unit Scale**.
- Forward: **Z Forward**.
- Up: **Y Up**.
- Studio Importer: World Forward **Front**, World Up **Top**, Scale Unit **Stud**.

Check the Import Preview before committing. Do not mix an old 0.01-scale workflow with FBX Unit Scale; pick one pipeline and validate it with a known-size test object.

## Export sequence

1. Save the editable .blend source.
2. Select only the intended export collection/objects.
3. Remove cameras, lights, staging meshes, and reference boards from the export selection.
4. Inspect applied transforms, modifiers, normals, UVs, materials, and names.
5. Ensure each individual general-purpose mesh is within the current 20,000-triangle guidance; specialised avatar asset categories may have different limits.
6. Prepare simplified collision meshes/proxies where appropriate.
7. Export FBX with Path Mode Copy, Embed Textures where applicable, selected objects only, FBX Unit Scale, Z Forward, Y Up, and Add Leaf Bones disabled.
8. Disable Bake Animation for static props. Enable and configure it only for an animation export.
9. Import into Studio and inspect warnings, size, orientation, hierarchy, materials, pivots, and collision behaviour in Play mode.

## Automation

- Run `scripts/roblox_preflight.py` with the intended mesh objects selected. It reports geometry, scale, UV, material, and modifier concerns without modifying the scene.
- Review the report before export.
- Run `scripts/export_selected_fbx.py` only after checking its output-path setting and selecting the intended export objects. The script exports selected objects only and uses the documented static-asset FBX preset.
- Use `assets/ASSET_HANDOFF_TEMPLATE.md` for a concise delivery record.

## Geometry, materials, and collision

- General Roblox mesh guidance: maximum 20,000 triangles per individual mesh. Check category-specific rules for avatars/accessories.
- A MeshPart has one material assignment. Use separate meshes for independent material assignments or a suitable texture atlas/PBR workflow.
- Visual geometry and collision geometry solve different problems. Use a simple box/hull/proxy for ordinary player contact; reserve detailed collision for interactions that need it.
- Check the actual imported result. An export completing does not prove that scale, textures, hierarchy, or collision imported correctly.

## Further resources

- `references/studio-import-checklist.md` — import settings, common failure checks, and acceptance criteria.
- `scripts/roblox_preflight.py` — read-only mesh and scene report.
- `scripts/export_selected_fbx.py` — selected-object static FBX export.

## Completion checklist

- Source .blend is saved.
- Only intended objects are selected for export.
- Per-mesh triangle counts meet the relevant category limit.
- UVs and material assignments are valid for the chosen pipeline.
- Correct scale/axis settings are used consistently.
- Studio import warnings have been reviewed.
- Imported scale, orientation, hierarchy, textures, pivots, and collision have been tested.
- Handoff notes state what was actually checked.
