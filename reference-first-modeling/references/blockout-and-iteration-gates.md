# Blockout and iteration gates

## Rule
Do not advance an asset because it looks attractive in one render. Advance it when the current stage passes its acceptance checks.

## Gate A — silhouette
Pass when the outer contour, major proportions, orientation, and negative spaces read correctly from primary reference views. Reject when the asset is recognisable only because of colour or decoration.

## Gate B — primary volumes
Build only large masses and major cut-outs. Check front, side, top, and three-quarter views. Reject misplaced panels, recesses, rims, or cavities even when the render looks polished.

## Gate C — component layout
Separate parts only when they need independent material, movement, replacement, export, or collision handling. Verify gaps, overlaps, attachment faces, and pivot locations.

## Gate D — surface construction
Choose loops, bevels, curves, Solidify, or Booleans by shape and function. Inspect transitions and thickness. Prevent decorative seams from becoming accidental holes or paper-thin shells.

## Gate E — material and detail
Add only details supported by references. Review close-up and gameplay-distance views. Remove detail that disappears at the intended camera distance or introduces visual noise.

## Gate F — handoff
Confirm the source scene is organised, preview views are saved, names are clear, and assumptions are documented. Roblox import validation is a separate gate.

## Revision loop
For each review, write: defect observed; evidence/view; likely cause; smallest corrective change; views to recheck; result; remaining issue. Change one major variable at a time when practical.

## Stage score
Score silhouette, proportion, volume placement, negative space, component alignment, surface quality, and gameplay readability:
- 0 = clear failure;
- 1 = usable but needs revision;
- 2 = accepted for this stage.

A critical silhouette or scale item scoring 0 blocks the stage. Do not average away a critical defect with decorative polish.
