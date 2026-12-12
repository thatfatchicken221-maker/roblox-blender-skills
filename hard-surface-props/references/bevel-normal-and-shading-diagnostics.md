# Bevel, normal, and shading diagnostics

## Bevel purpose
A bevel catches light and communicates edge treatment. Its width should reflect object scale, material, and final camera distance. One global value rarely suits every part.

## Before adding bevels
- Apply scale or use a workflow that accounts for it correctly.
- Check that adjacent edges have room for the intended width.
- Decide whether an edge should look sharp, softened, rolled, or machined.
- Keep bevel language consistent across parts that share construction.

## Diagnose common defects
**Overlapping bevels:** narrow faces collapse or bands become uneven. Reduce width, limit affected edges, or redesign the junction.

**Pinched corners:** bevels converge in cramped geometry. Simplify the junction or separate intersecting parts where appropriate.

**Wavy highlights:** inspect geometry, normals, and topology under a broad moving light.

**Dark/bright streaks:** check duplicate geometry, non-planar faces, normals, and triangulation. Weighted normals cannot repair poor topology.

**Bevel dominates at game distance:** reduce width or reserve large bevels for hero edges.

## Normal and smoothing review
Use smooth shading for intended curved surfaces and hard transitions for crisp panels. Weighted normals may improve broad flat surfaces with bevels, but they are a shading tool, not a geometry fix. Avoid stacking normal treatments without a clear reason.

## Diagnostic sequence
1. Inspect solid shading.
2. Use a neutral material.
3. Rotate a broad light or the model.
4. Toggle bevel and normal modifiers individually.
5. Inspect wireframe around defects.
6. Compare silhouette and highlight path with the reference.
7. Recheck after Studio import.

## Acceptance
Highlights are continuous where intended, sharp edges remain crisp, bevels do not collapse, and the form reads at gameplay distance.
