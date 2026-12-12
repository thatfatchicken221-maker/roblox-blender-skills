# Scene scale, origins, and transform preflight

## Establish scale first
Use Roblox's documented Blender setup as the baseline: Scene Units set to Unit System **None** and Rotation **Degrees**. Keep a known-size proxy or measurement in the scene until the scale pipeline passes a round-trip test.

Roblox documents FBX Unit Scale as the recommended FBX method for preserving scale in the standard workflow. Do not mix multiple scale workarounds. Choose one pipeline and validate it.

## Origins
Set origins deliberately:
- static prop: useful placement point, often its base or meaningful centre;
- hinged object: hinge axis;
- wheel/rotating part: rotation centre;
- rig: intended root/origin from the target specification.

An origin convenient for editing may be wrong for Studio placement or runtime motion. Document offsets between visual mesh and intended pivot.

## Transform checks
Inspect object scale/rotation, parent transforms, modifiers, origin location/orientation, dimensions, negative/non-uniform scale, hidden objects, and unwanted duplicates. Apply transforms only when safe for the rig and modifiers; doing so blindly can change bevel behaviour or animation relationships.

## Known-size test
1. Create a simple proxy with recorded dimensions.
2. Export using the chosen settings.
3. Import into Studio.
4. Compare Studio dimensions with the target.
5. Confirm orientation and placement.
6. Save the accepted preset and document Blender/Studio versions.

Avatar and specialised categories have additional requirements; use their templates and specifications.
