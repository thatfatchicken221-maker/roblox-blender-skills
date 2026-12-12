# Mechanical pivots and rigid assembly

## Use object pivots for rigid mechanisms
Doors, lids, levers, wheels, and hinged panels usually need separate rigid components with origins or parent Empties on the true rotation axis. A mechanical pivot is not the same as a skinned bone hierarchy.

## Establish the pivot
Use hinge/axle centre or designed axis, supported by reference evidence or measured coordinates. Before parenting, record the mesh world transform. After parenting, confirm the world transform is unchanged and inspect local axes.

## Test the full motion
Move through the entire arc and check collisions with the body, cables, handles, trim, wrong child-parenting, pivot drift, and rotation direction. Do not test endpoints only.

## Rigid hierarchy
Use a clear assembly root, static assembly, and moving child groups. Avoid circular or unexplained nested parenting. Keep Blender-only control helpers out of export unless required.

## Studio handoff
Document component names, pivot locations, axis direction, travel limits, and intended runtime behaviour. Blender animation does not create Studio constraints, scripts, or interaction logic automatically.
