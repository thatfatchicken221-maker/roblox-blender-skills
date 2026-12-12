# Scene scale, origins, and transform preflight

## Configure Blender for the Roblox workflow

Roblox's documented Blender setup uses:
- Scene Properties → Units → Unit System: **None**
- Scene Properties → Units → Rotation: **Degrees**

Keep a known-size proxy in the scene until the Blender-to-Studio pipeline has passed a round-trip test. Use clear dimensions and a measurement note rather than relying on visual guesswork.

## Choose one scale method

For FBX, Roblox recommends **Apply Scalings: FBX Unit Scale**, with other scale values left at defaults. Roblox documents other methods, such as export scale 0.01 or scene Unit Scale 0.01, but these are alternatives—not extra multipliers to layer on top of the recommended method.

Do not change scene scale, object scale, FBX scale, and Studio Scale Unit independently to compensate for one another. Validate the whole pipeline with one known-size test object.

For the standard Blender-to-Studio import:
- World Forward: **Front**
- World Up: **Top**
- Scale Unit: **Stud**

Use **Insert Using Scene Position** when the imported object should retain its Blender scene position.

## Origins and pivots

Pick an origin based on how the asset will be placed or moved:
- static prop: base or meaningful placement point;
- door: hinge axis;
- wheel: axle/rotation centre;
- multi-part mechanism: one deliberate pivot per moving component;
- rig: root and hierarchy required by the target rig.

Document any offset between the mesh geometry and its intended pivot. A convenient modelling origin is not automatically a good gameplay pivot.

## Transform preflight

Inspect:
- object scale and rotation;
- parent transforms and hierarchy;
- negative or non-uniform scale;
- modifier stack and whether applying it is safe;
- origin position and orientation;
- object dimensions;
- hidden export objects and duplicate geometry;
- whether separate moving parts have independent pivots.

Apply transforms only when safe for the modifiers, rig, and intended hierarchy. Applying everything indiscriminately can change bevel behaviour or animation relationships.

## Known-size test

1. Create a simple proxy with recorded Blender dimensions.
2. Export with the chosen FBX settings.
3. Import into Studio using World Forward Front, World Up Top, and Scale Unit Stud.
4. Compare imported dimensions with the recorded target.
5. Confirm orientation, origin, and placement.
6. Save the accepted preset and record Blender and Studio versions.

If dimensions differ, check the scene convention, object transforms, FBX Apply Scaling, and Studio Scale Unit as one system. Avoid adding a second scale workaround before repeating the test.

## Category exception

Avatar bodies, accessories, layered clothing, and rigged assets can have additional scale, pivot, cage, and hierarchy rules. Use their current category-specific templates and Creator Hub specifications rather than assuming the general static-mesh pipeline applies.
