---
name: reference-first-modeling
description: Analyse visual references, derive proportions, plan asset construction, and produce consistent Blender review views. Use when creating or revising a Roblox prop, environment asset, or character from images, screenshots, or product references.
---

# Reference-First Modelling

Use this skill when an asset needs to match a supplied image or a specific real-world design. Treat the reference as the design source, not loose inspiration.

## Production sequence

1. **Collect references.** Identify the exact object/version. Separate primary references from mood references. Prefer front, side, rear, top, and three-quarter views of the same variant.
2. **Extract measurable facts.** Record silhouette, width/height/depth ratios, openings, major part boundaries, thicknesses, visible seams, material regions, and moving parts. Mark estimates separately from observed facts.
3. **Set scale.** Choose a known Roblox scale anchor (for example, a character proxy or a known stud dimension). Use Blender Scene Units: Unit System **None**, Rotation **Degrees** for a Roblox-oriented scene.
4. **Plan components.** List each component, dimensions, material, pivot, movement, and whether it needs separate collision.
5. **Block out.** Match the silhouette and negative spaces before bevels, fasteners, seams, or micro-detail.
6. **Build production geometry.** Select mesh, curve, Boolean, solidify, or sculpt methods according to the form. Keep major forms editable while proportions are changing.
7. **Compare views.** Use orthographic views to judge proportion; use perspective and gameplay-distance views to judge the final read.
8. **Revise by impact.** Correct silhouette, major proportions, openings, and component placement before small details.
9. **Handoff.** Save the .blend source, preview angles, and an asset sheet describing dimensions, hierarchy, materials, pivots, and known assumptions.

## Reference review cameras

When a model exists and a consistent review set is useful, run `scripts/create_review_cameras.py` from Blender's Text Editor. It creates front, side, top, and three-quarter cameras around selected mesh objects. It does not alter mesh geometry or materials.

## Modelling judgement

- Do not invent hidden details that the references cannot support. Use simple hidden construction until more evidence exists.
- Use image ratios for a single-view reference and label inferred dimensions as estimates.
- Keep camera focal length, orthographic framing, and lighting stable when comparing iterations.
- Judge the model both as a close-up asset and at the intended Roblox gameplay distance.
- Geometry carries silhouette, thickness, openings, and cast-shadow features. Textures carry fine surface colour and micro-detail.

## Scene organisation

Use predictable collections such as `ASSET_ROOT`, `GEO`, `DETAILS`, `MOVING_PARTS`, `COLLISION`, and `CAMERAS`. Name objects by function, not temporary creation order.

## Further resources

- `references/reference-analysis-workflow.md` — image breakdown, proportion worksheet, camera comparison, and iteration rubric.
- `scripts/create_review_cameras.py` — non-destructive review-camera generator.

## Completion checklist

- Main silhouette and proportions match the strongest references.
- Openings and negative spaces have the right shape and depth.
- Major parts and seams are in the correct locations.
- Moving parts have plausible pivots and clearance.
- No visible intersections, floating pieces, or unexplained geometry.
- The model reads clearly beside a Roblox scale proxy.
- Assumptions and missing references are documented.
