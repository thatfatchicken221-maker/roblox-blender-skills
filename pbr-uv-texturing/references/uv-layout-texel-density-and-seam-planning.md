# UV layout, texel density, and seam planning

## Prepare before unwrapping
Finalize the main modeling changes first. Mark hard edges and natural construction boundaries. Decide which surfaces need continuous detail and which can tolerate a seam.

## Seam placement
Prefer hidden surfaces, hard corners, material boundaries, and natural panel joins. Avoid placing seams across hero features or high-contrast patterns unless they can be concealed or painted cleanly.

## Unwrap and inspect
1. Mark seams based on shape and camera use.
2. Unwrap the mesh.
3. Inspect curved surfaces for stretch and compression.
4. Check island rotation for directional materials.
5. Pack with enough padding for the chosen resolution and filtering.
6. Confirm the Roblox UV set remains inside 0–1.
7. Check overlaps deliberately: stacked/mirrored islands may be useful but prevent unique baked detail.

## Texel density
Use consistent density across surfaces that should have similar sharpness. Reserve higher density for focal areas only when their use justifies it. Hidden undersides usually do not need the same allocation as hero-facing surfaces. Record the target texture size and density so future edits do not silently reduce quality.

## Padding and acceptance
UV islands need space to reduce edge bleeding during filtering and mip selection. The correct margin depends on texture size and workflow; inspect exported maps instead of relying on one universal pixel value.

Pass when important surfaces read clearly, seams are defensible, stretch is acceptable, padding is suitable, overlap is intentional, and the layout matches the intended single-UV-set Roblox workflow.
