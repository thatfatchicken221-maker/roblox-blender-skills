# Production topology and mesh cleanup

## Choose topology by function
- **Quads:** predictable loops, subdivision, and deformation.
- **Triangles:** valid in game meshes; place them where they do not create visible shading defects.
- **N-gons:** use cautiously on flat non-deforming regions when triangulation is predictable. Avoid fragile concave n-gons on curved shading-critical surfaces.
- **Open surfaces:** acceptable when intentionally modeled as sheets/cards; defects only when the receiving use requires a closed volume.

Roblox's general mesh guidance calls for watertight geometry, volume, and quads where possible. Check stricter requirements for the actual asset category.

## Cleanup inspection
Look for duplicate/coincident vertices, loose geometry, zero-area faces, unintended internal surfaces, non-manifold edges, flipped normals, self-intersections, thin walls, and unnecessary dense loops.

Treat an audit report as a list of questions, not an automatic delete list. Boundary edges can be intentional; non-manifold edges require context before repair.

## Triangulation awareness
The receiving engine evaluates triangles even when you edit with quads. Inspect how important quads and n-gons split. Avoid long, twisted, non-planar faces where the diagonal changes silhouette or shading.

## Keep meshes efficient
Spend geometry on silhouette, curvature, openings, contact surfaces, and deformation. Reduce hidden subdivisions and detail that is invisible at target distance. Do not decimate blindly; recheck silhouette, UV distortion, and shading afterwards.

## Final audit
Record triangle count per individual mesh, intended boundary openings, non-manifold warnings, and reasons for exceptions. A clean report is useful only when interpreted in context.
