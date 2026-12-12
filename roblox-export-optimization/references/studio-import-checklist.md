# Roblox Studio import checklist

## Before export
- Save the editable .blend source.
- Select only intended export objects.
- Confirm dimensions, transforms, object names, pivots, normals, UVs, and material assignments.
- Check triangle count per individual mesh and the current category-specific Creator Hub requirements.
- Decide whether collision needs a simplified proxy.

## Documented Blender FBX preset
For the documented Blender workflow, use FBX Unit Scale, Forward Z, Up Y, and selected objects only. For static props, disable animation baking. Use Path Mode Copy and Embed Textures where suitable. Settings may vary with Blender exporter versions; inspect the actual exporter UI.

## Studio import
Use the Importer preview. For the documented Blender workflow, check World Forward Front, World Up Top, and Scale Unit Stud as applicable. Review warnings before committing.

## Acceptance checks
- Correct dimensions relative to a known-size proxy.
- Correct orientation and placement.
- Expected object hierarchy and names.
- Textures load and PBR response is plausible.
- Pivots/moving components behave as expected.
- Collision works in Play mode.
- Animation clips play on the intended rig, if applicable.

## Troubleshooting
Scale wrong: check scene scale, FBX scaling option, and Studio Scale Unit as one consistent pipeline.
Orientation wrong: re-check Blender and Studio axis settings together.
Textures missing: check UVs, map names, image paths, and embedding/packaging.
Unexpected hierarchy: inspect format-specific importer behaviour.
Collision poor: simplify or separate collision geometry and retest in Studio.