# Boolean hard-surface and cutter design

## When to use Booleans
Booleans are useful for holes, slots, sockets, vents, panel recesses, and intersections. They are not a substitute for checking resulting topology.

## Cutter planning
1. Name the cutter by its purpose.
2. Align it to the feature and target surface.
3. Extend it fully through the intended cut region.
4. Avoid coplanar faces and cutters that barely touch the target.
5. Check nearby features for accidental intersections.
6. Keep cutters in a dedicated collection while editing.

For a recess, decide whether the design needs real depth, a separate inset part, or a texture. A dark rectangle is not automatically a physical opening.

## Modifier strategy
Keep the Boolean non-destructive while the form is changing. Use solver and self-intersection options available in the installed Blender version; inspect the actual modifier panel because options can change. Apply only when downstream topology or export requires it, and save a new project version first.

## Inspect the result
Check sliver faces, short edges, thin walls, broken shells, pinching, shading breaks, internal faces, open boundaries, and triangulation after export conversion. Do not blindly dissolve small faces: a small face may preserve a real corner or transition.

## Choose the right method
Use loops when edge flow or deformation matters; curves for cables and swept trim; separate inserts for distinct material or movement; textures for details that do not affect silhouette.

## Acceptance
A Boolean feature passes when the outline is clean, the intended opening/recess reads correctly, surrounding surfaces shade properly, and topology meets the target platform's requirements.
