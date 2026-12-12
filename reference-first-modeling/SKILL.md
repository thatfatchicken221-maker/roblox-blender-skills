---
name: roblox-reference-first-modeling
description: Reference analysis, proportion planning, blockout, production modelling, and visual comparison for Roblox assets created in Blender.
---

# Reference-First Roblox Modelling — V2

## Purpose
A production workflow for translating supplied images and design references into accurate, readable Roblox assets.

## Reference analysis
1. Gather the user's reference images and identify the exact asset/version shown.
2. Record the primary silhouette, overall width/height/depth ratios, large component boundaries, openings, edge radii, and visible construction seams.
3. Identify material regions and distinguish geometry details from texture details.
4. Mark visible moving parts and estimate their pivot axes.
5. Build a reference board with front, side, top, rear, and three-quarter views when available. Keep all views from the same product variant.
6. Separate observed facts from estimated dimensions. Use a known object or Roblox character as a scale reference where possible.

## Proportion worksheet
Create a short table with:
- Overall dimensions and chosen unit scale.
- Major component dimensions.
- Component centre positions.
- Opening sizes and wall thicknesses.
- Pivot positions and motion clearances.
- Material regions.
- Details that need close-up reference.

For a single image, use image ratios to create a proportional model brief. Keep hidden geometry simple until additional reference is available.

## Blender scene setup
Organise the scene into collections:
- ASSET_ROOT
- GEO
- DETAILS
- MOVING_PARTS
- COLLISION
- MATERIAL_PREVIEW
- CAMERAS

Use descriptive object names and a stable asset origin. Establish a Roblox character or dimension proxy at the start of the project so scale remains consistent.

## Blockout sequence
1. Create the main bounding volumes.
2. Match the silhouette in front, side, top, and three-quarter views.
3. Place major openings and negative spaces.
4. Add secondary shapes and functional interfaces.
5. Check the proportions at the intended gameplay camera distance.
6. Only then add bevels, small hardware, seams, and surface detail.

Use a matching orthographic camera for reference comparisons. Use perspective for the final shape and presentation review.

## Production modelling sequence
- Choose mesh, curve, Boolean, or sculpt methods according to the form.
- Keep large forms editable and non-destructive during iteration.
- Use real thickness for rims, shells, flanges, panels, and openings.
- Establish clean edge flow around important silhouettes and cut-outs.
- Add bevels according to physical scale and the highlight they should produce.
- Separate parts that need independent materials, pivots, collision, or replacement.
- Use instances or linked duplicates for repeated identical components.
- Keep internal construction efficient when it cannot be seen or interacted with.

## Visual comparison
Render or inspect:
1. Front orthographic.
2. Side orthographic.
3. Top orthographic.
4. Three-quarter perspective.
5. Close-up of the main identifying feature.
6. Gameplay-distance view beside a Roblox character scale proxy.

Compare silhouette first, then component placement, curvature, edge treatment, material response, and small detail. Work from the largest visible mismatch to the smallest.

## Blender Python project pattern
For procedural assets:
- Organise creation into functions for dimensions, mesh generation, modifiers, materials, hierarchy, and export preparation.
- Give generated objects stable names.
- Use collections to group related objects.
- Check that required objects and materials exist before changing them.
- Keep scripts rerunnable by replacing or updating objects with known names.
- Use Blender's data API for reliable scene construction; use operators for tasks that require Blender's operator context.
- Inspect operator properties when scripts depend on Blender-version-specific settings.

## Final model review
- Silhouette and proportions match the reference.
- Major component boundaries are correctly placed.
- Openings and negative spaces have correct shape and depth.
- Curved surfaces have even highlights.
- No unintended intersections, floating parts, or shading breaks.
- Moving parts have correct pivots and clearance.
- Object scale and origin suit Roblox Studio placement.
- The model reads correctly at normal player distance.

## Output structure
Provide the editable Blender scene, export folder, texture folder, and a small set of reference-angle previews. Include a compact asset sheet listing dimensions, object hierarchy, materials, pivots, collision approach, and export format.
