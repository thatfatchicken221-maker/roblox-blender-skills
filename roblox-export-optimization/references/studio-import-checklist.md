# Roblox Studio import checklist

Use this checklist after the Blender-side export. Complete it for the actual file you intend to use.

## A. Pre-export readiness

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

## B. Ordinary static FBX baseline

- [ ] Include: Limit to Selected Objects.
- [ ] Transform: Apply Scalings = FBX Unit Scale.
- [ ] Transform: Forward = Z Forward.
- [ ] Transform: Up = Y Up.
- [ ] Path Mode = Copy and Embed Textures enabled when appropriate.
- [ ] Add Leaf Bones disabled.
- [ ] Bake Animation disabled.
- [ ] Export to a versioned output path.

These are baseline settings for ordinary static assets. Use the target category's specific workflow for rigs, avatar bodies, and accessories.

## C. Studio 3D Importer preview

- [ ] Review importer warnings before committing the import.
- [ ] World Forward = Front.
- [ ] World Up = Top.
- [ ] Scale Unit = Stud.
- [ ] Enable Insert Using Scene Position when the asset should retain its Blender scene placement.
- [ ] Confirm the intended import grouping/model behaviour.
- [ ] Confirm the asset imports as the expected number of objects.

## D. Studio acceptance

- [ ] Dimensions match a known-size reference.
- [ ] Orientation and placement are correct.
- [ ] Hierarchy and names are understandable.
- [ ] Materials and textures appear as intended.
- [ ] No unexplained missing-map or import warnings remain.
- [ ] Pivots and moving components behave as expected.
- [ ] Collision behaves correctly in Play mode.
- [ ] Animation plays on the intended rig, if applicable.
- [ ] The asset has been checked in its actual gameplay context.

A successful import dialog is not enough. Test player interaction and moving assemblies in Play mode where relevant.

## E. Release record

Record asset/version, Blender version, Studio test date, export settings, triangle counts, dimensions, texture status, collision approach, warning resolution, and known limitations. Keep the editable `.blend` source with the exported deliverable.

For symptom-by-symptom diagnosis and pass/fail criteria, use `studio-import-qa.md`.
