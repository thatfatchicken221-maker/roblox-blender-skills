# Studio import troubleshooting and acceptance

This guide diagnoses the most common differences between a clean Blender export and the asset that appears in Roblox Studio.

## Diagnostic sequence

1. Read every warning in the Studio 3D Importer preview.
2. Check dimensions and orientation before investigating materials or collision.
3. Check object hierarchy and pivots.
4. Check textures/materials.
5. Check collision and gameplay behaviour in Play mode.
6. Change one setting at a time and re-import a fresh test file. Do not stack unrelated fixes.

## Symptom-to-cause guide

### Asset is too large or too small
Check Blender Scene Units, object transforms, FBX Apply Scalings, other scale values, and Studio Scale Unit together. The default in this pack is Blender Unit System None, Rotation Degrees, FBX Unit Scale, and Studio Scale Unit Stud. Compare against a known-size proxy. Do not add a 0.01 scale workaround on top of FBX Unit Scale.

### Asset is rotated or facing the wrong direction
Check Blender FBX Forward = Z Forward and Up = Y Up. In Studio, check World Forward = Front and World Up = Top. Verify the asset's own local orientation and origin before applying corrective rotations.

### Asset appears at the wrong position
Inspect object origins, parent transforms, and scene placement. In Studio, use Insert Using Scene Position when preserving the Blender scene location is intended. Check whether helper objects or parent transforms were included in the export.

### Textures are missing or incorrect
Check UV assignment, image file paths, supported image formats, material setup, Path Mode Copy, and Embed Textures. Confirm whether the workflow embeds images or hands them off separately. A material name alone does not guarantee the texture image is packaged.

### Object hierarchy is unexpected
Review the selected object list, parent-child structure, helper objects, and whether the Studio importer is grouping multiple objects as a Model. Remove accidental duplicates and use clear names before exporting again.

### Pivots or moving parts do not behave correctly
Check the origin of each moving part, parent relationships, axis alignment, and whether independent parts were exported separately. Confirm that the intended Studio constraints or scripts exist; a Blender pivot alone does not create runtime behaviour in Studio.

### Collision blocks the wrong areas or misses intended contact
Check the Studio MeshPart CollisionFidelity property and the shape of the collision proxy. Test holes, doorways, walkable surfaces, narrow clearances, and moving parts with a player character in Play mode. Simplify or split proxies when necessary.

### Animation is missing
Do not use the static export preset. Check armature and mesh selection, target rig, action/frame range, animation export options, and the relevant category-specific Roblox instructions. Roblox's general modeling requirements state that a mesh/model export supports a single animation track; multiple animations require separate exports.

### Importer reports warnings
Read the exact warning and identify which object or feature it names. Correct the source issue where possible. Do not assume every warning is harmless, and do not mark the asset accepted while unexplained warnings remain.

## Acceptance gates

A standard static prop passes only when:
- dimensions and orientation match the target;
- expected objects and hierarchy are present;
- materials and textures are correct;
- the intended pivot/placement is correct;
- collision behaves correctly in the target experience;
- no unresolved import warning changes the result.

A specialised avatar, accessory, or animated asset must also pass its current category-specific validation. These static-prop gates do not replace those requirements.

## Test record template

- Asset/version:
- Blender version:
- Studio test date:
- File format:
- Expected dimensions:
- Imported dimensions:
- Export preset:
- Studio import settings:
- Triangle counts:
- Texture status:
- Collision method and result:
- Warnings and resolution:
- Known limitations:
- Tester / evidence:

Never claim an asset was Studio-tested unless the actual import and relevant gameplay checks were completed.

## Official references

- Blender workflow: https://create.roblox.com/docs/art/blender
- General modeling specifications: https://create.roblox.com/docs/art/modeling/specifications
- Export requirements: https://create.roblox.com/docs/art/modeling/export-requirements
- CollisionFidelity enum: https://create.roblox.com/docs/reference/engine/enums/CollisionFidelity
