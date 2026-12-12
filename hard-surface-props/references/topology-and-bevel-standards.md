# Topology and bevel standards

## Choose topology for the job
- Quads are useful for controlled subdivision, deformation, and predictable edge flow.
- Triangles are valid in final game meshes; inspect their placement on curved silhouettes and shading-critical areas.
- N-gons can be acceptable on flat, non-deforming regions when triangulation is predictable. Avoid fragile concave n-gons across curved surfaces.
- Use curves for consistent-section pipes and cables; convert only when the downstream pipeline requires meshes.

## Bevel diagnosis
Check for overlapping bevel widths, pinched corners, uneven highlight bands, tiny sliver faces, and bevels that change with unapplied scale. Bevel width should be chosen relative to the object's dimensions and the final camera distance.

## Shading
Use smooth shading for curved surfaces. Use sharp edges/weighted normals only where they improve flat-panel shading without hiding poor geometry. Inspect under a broad neutral light and rotate the model; a single flattering view can conceal defects.

## Mesh audit interpretation
Boundary edges are expected on intentional open sheets. Non-manifold edges are not automatically defects until the intended shell construction is considered. Review loose elements and degenerate faces before cleanup; do not blindly delete geometry.