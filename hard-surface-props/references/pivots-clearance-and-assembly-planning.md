# Pivots, clearance, and assembly planning

## Separate parts for a reason
Create separate objects when components move independently, use different materials, are replaceable, collide differently, or must export separately. Avoid splitting one continuous shell without a production reason.

## Plan each pivot
Record pivot location, rotation/translation axis, travel range, parent component, clearance envelope, closed/open positions, and whether the part must remain rigid.

Place the origin or a parent Empty on the intended axis. After parenting, compare the world transform before and after to ensure the mesh has not shifted.

## Clearance tests
Move the part through the full motion arc, not only endpoints. Check nearby surfaces, cables, handles, trim, and player interaction areas. A part that clears at 0 and 90 degrees can still intersect between them.

## Assembly logic
Use a stable hierarchy: assembly root, static body, moving subassemblies, and child details. Avoid circular parenting and unexplained nested transforms. Keep names consistent with the Studio handoff.

## Animation readiness
Define closed pose, open pose, travel direction, speed, and stop limits. Attach moving details to the correct parent. Test simple keyframes before polishing the animation.

## Roblox handoff
Document moving parts, pivot locations, hierarchy, and desired runtime behaviour. Blender pivots are not Roblox constraints or gameplay scripts; Studio-side setup may still be required.
