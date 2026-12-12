# Collision proxies and Roblox mesh budgets

## Keep appearance and collision separate

The render mesh communicates form and materials. Collision determines how characters and physics interact with the asset. These jobs often need different geometry.

Use simple collision for props that players only need to walk around, stand on, or bump into. Use more detailed collision only when gameplay requires accurate holes, channels, narrow passages, or complex contact.

## MeshPart CollisionFidelity options

Roblox currently documents these MeshPart options:
- **Box** — a bounding box around the visual mesh; fastest and simplest, but least shape-accurate.
- **Hull** — the convex hull of the visual mesh; useful for broad convex forms, but it fills concavities.
- **Default** — voxel-based convex-hull decomposition; relatively fast but may be inaccurate around holes, doorways, and cavities.
- **PreciseConvexDecomposition** — more accurate convex-hull decomposition for complex shapes, with tolerances that may trade some accuracy for fewer hulls.
- **Tunable** — supports precision tuning of convex decomposition.

Check the current Studio property and engine documentation before choosing. Availability and behaviour may vary with the target workflow. A Blender collision proxy does not automatically select the Studio CollisionFidelity value.

## Proxy construction rules

1. Give proxy objects clear names, such as `COLLISION_Main` or `COLLISION_Door`.
2. Remove bolts, grooves, handles, and tiny decorative parts unless players must physically interact with them.
3. Preserve walkable tops, intended openings, and required clearance.
4. Split separate moving parts when one combined collider would block their motion.
5. Avoid thin slivers, tiny gaps, and overlapping proxy parts that can snag characters.
6. Keep the proxy aligned with the visual asset and document any intentional simplification.

## General mesh geometry budget

Roblox's current general modeling specification states that an individual general mesh must not exceed **20,000 triangles**. Avatar bodies and accessory categories have their own requirements and may have lower limits. Treat 20,000 as a per-mesh ceiling for general meshes—not a target and not a universal avatar budget.

The same general specification requires watertight geometry without exposed holes or backfaces, quads where possible, and non-zero volume. Review evaluated geometry after modifiers. Do not rely only on the base mesh's polygon count.

## Studio test plan

- Walk around the asset and approach it from multiple sides.
- Test standing, jumping, and required player contact.
- Test door/hinge/wheel motion through its full range.
- Confirm intended openings remain passable.
- Check for snagging, floating, unexpected blocking, or unwanted gaps.
- Test the actual MeshPart collision setting in Studio and Play mode.

Record the chosen collision method, known approximations, and the Studio test result.
