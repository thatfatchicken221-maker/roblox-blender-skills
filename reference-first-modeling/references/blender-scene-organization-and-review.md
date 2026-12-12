# Blender scene organization and visual review

## Scene structure
Separate asset geometry, rigging, collision, references, review cameras/lighting, and export staging into clearly named collections. Suggested names: `ASSET_GEO`, `ASSET_RIG`, `ASSET_COLLISION`, `REFERENCES`, `REVIEW`, and `EXPORT_STAGING`. Inspect the actual export selection; do not rely on collection names alone.

## Object naming
Use descriptive stable names such as `Body_Main`, `Panel_Left`, `Wheel_Front_L`, and `Pivot_Lid`. Avoid default names, random suffixes, and unexplained abbreviations. Keep names consistent with the handoff sheet.

## Non-destructive practice
- Keep editable source geometry until the design is approved.
- Name important modifiers by purpose.
- Apply modifiers only when required by the receiving pipeline.
- Keep references and staging objects out of export selection.
- Use linked duplicates for repeated components when appropriate.
- Save a version before destructive topology changes.

## Review cameras and lighting
Use front, side, top, and three-quarter views, plus close-ups for critical joints and seams. Broad neutral lighting reveals curvature, flat-panel shading, bevel consistency, and normal issues. Keep dramatic presentation lighting separate from diagnostic lighting.

## Distance review
Inspect close-up for topology and texture defects; typical gameplay distance for shape/material readability; and far distance for silhouette and unnecessary detail. Do not spend geometry on detail that is invisible at target distance unless it serves another function.

## Save and handoff
Save the source .blend, clean preview renders, hierarchy summary, and assumptions. Ensure the active scene and view make it obvious which collection is the deliverable.
