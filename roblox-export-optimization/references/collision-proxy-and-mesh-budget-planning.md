# Collision proxy and mesh budget planning

## Visual mesh and collision are different jobs
The render mesh communicates shape and material. Collision geometry defines player and physics interaction. They do not need identical topology.

Use simple collision when players only need to stand on, walk around, or bump into an object. Use more detailed collision only when gameplay depends on cavities, narrow passages, or a close physical fit.

## Studio collision choices
Roblox MeshPart collision fidelity includes Box, Hull, and Default:
- **Box:** simple bounds and small/non-interactive props.
- **Hull:** broad convex shapes without important cavities.
- **Default:** approximate concave shape where interaction needs it.

Check current MeshPart documentation and test actual behaviour. A Blender collision mesh does not automatically set the desired Studio collision mode.

## Proxy design
Keep collision objects simple and clearly named. Remove decorative bolts, grooves, and tiny protrusions unless interaction requires them. Preserve walkable tops and required openings. Avoid tiny gaps that snag characters. Use separate proxies for moving assemblies when needed.

## Geometry budgets
Roblox's general mesh specification states that an individual general mesh cannot exceed 20,000 triangles; avatar categories have their own, often stricter, limits. Use the current category-specific budget. Spend triangles on silhouette, curvature, and function rather than hidden subdivisions.

## Test plan
Test walk-up, walk-around, movement/jumping contact if relevant, moving parts through their full travel, and intended interaction. Review collision and visual mesh in Studio. Document collision fidelity and approximations.
