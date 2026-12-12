# Roblox Studio import validation and troubleshooting

Use this guide after the Blender-side export. Complete the checks on the actual FBX and imported asset, not only on the Blender source.

## 1. Pre-export readiness

- [ ] Save a versioned editable `.blend` source.
- [ ] Confirm the asset category: static mesh, multi-part model, moving assembly, rigged asset, or avatar/accessory category.
- [ ] Select only intended export objects.
- [ ] Exclude cameras, lights, reference boards, staging meshes, unused duplicates, and hidden helpers.
- [ ] Check evaluated triangle count per individual mesh against the current category rules.
- [ ] Check watertightness, exposed holes/backfaces, non-zero volume, and normals.
- [ ] Confirm UV maps, material assignments, image paths, and texture packaging.
- [ ] Confirm object names, hierarchy, dimensions, origins, and pivots.
- [ ] Decide whether a simplified collision proxy is needed.
- [ ] Confirm the project uses one documented scale pipeline.

## 2. Ordinary static FBX baseline

For an ordinary static prop, use this documented baseline:

- Include: **Limit to Selected Objects**.
- Apply Scalings: **FBX Unit Scale**.
- Forward: **Z Forward**.
- Up: **Y Up**.
- Path Mode: **Copy**, with Embed Textures when appropriate.
- Add Leaf Bones: disabled.
- Bake Animation: disabled.

Use the target category's specific workflow for rigs, avatar bodies, and accessories. Verify actual exporter fields against the current Blender UI and Roblox Creator Hub guide.

## 3. Studio 3D Importer preview

- [ ] Review importer warnings before committing the import.
- [ ] World Forward = **Front**.
- [ ] World Up = **Top**.
- [ ] Scale Unit = **Stud**.
- [ ] Enable **Insert Using Scene Position** when the asset should retain its Blender scene placement.
- [ ] Confirm the intended import grouping/model behaviour.
- [ ] Confirm the asset imports as the expected number of objects.

A successful export dialog does not prove a correct Studio import.

## 4. Studio acceptance

- [ ] Dimensions match a known-size reference.
- [ ] Orientation and placement are correct.
- [ ] Hierarchy and names are understandable.
- [ ] Materials and textures appear as intended.
- [ ] No unexplained missing-map or import warnings remain.
- [ ] Pivots and moving components behave as expected.
- [ ] Collision behaves correctly in Play mode.
- [ ] Animation plays on the intended rig, if applicable.
- [ ] The asset has been checked in its actual gameplay context.

Test player interaction and moving assemblies in Play mode where relevant.

## 5. Troubleshooting by symptom

### Asset is too large or too small
Check Blender Scene Units, object transforms, FBX Apply Scalings, other scale values, and Studio Scale Unit together. This pack's default is Blender Unit System None, Rotation Degrees, FBX Unit Scale, and Studio Scale Unit Stud. Compare against a known-size proxy. Do not add a 0.01 scale workaround on top of FBX Unit Scale.

### Asset is rotated or facing the wrong direction
Check Blender FBX Forward = Z Forward and Up = Y Up. In Studio, check World Forward = Front and World Up = Top. Verify the asset's local orientation and origin before applying corrective rotations.

### Asset appears at the wrong position
Inspect object origins, parent transforms, and scene placement. In Studio, use Insert Using Scene Position when preserving the Blender scene location is intended. Check whether helper objects or parent transforms were included in the export.

### Textures are missing or incorrect
Check UV assignment, image file paths, supported image formats, material setup, Path Mode Copy, and Embed Textures. Confirm whether the workflow embeds images or hands them off separately. A material name alone does not guarantee that its texture image is packaged.

### Object hierarchy is unexpected
Review the selected object list, parent-child structure, helper objects, and whether Studio is grouping multiple objects as a Model. Remove accidental duplicates and use clear names before exporting again.

### Pivots or moving parts do not behave correctly
Check each moving part's origin, parent relationships, axis alignment, and whether independent parts were exported separately. Confirm that the intended Studio constraints or scripts exist; a Blender pivot alone does not create runtime behaviour in Studio.

### Collision blocks the wrong areas or misses intended contact
Check the Studio MeshPart CollisionFidelity property and the shape of the collision proxy. Test holes, doorways, walkable surfaces, narrow clearances, and moving parts with a player character in Play mode. Simplify or split proxies when necessary.

### Animation is missing
Do not use the static export preset. Check armature and mesh selection, target rig, action/frame range, animation export options, and the relevant category-specific Roblox instructions.

### Importer reports warnings
Read the exact warning and identify which object or feature it names. Correct the source issue where possible. Do not assume every warning is harmless or mark the asset accepted while unexplained warnings remain.

## 6. Release record

Record asset/version, Blender version, Studio test date, file format, expected and imported dimensions, export settings, Studio import settings, triangle counts, texture status, collision method and result, warnings and resolution, and known limitations. Keep the editable `.blend` source with the exported deliverable.

Never claim an asset was Studio-tested unless the actual import and relevant gameplay checks were completed.

## Official references

- Roblox Blender workflow: https://create.roblox.com/docs/art/blender
- Roblox general modeling specifications: https://create.roblox.com/docs/art/modeling/specifications
- Roblox export requirements: https://create.roblox.com/docs/art/modeling/export-requirements
- Roblox CollisionFidelity enum: https://create.roblox.com/docs/reference/engine/enums/CollisionFidelity
