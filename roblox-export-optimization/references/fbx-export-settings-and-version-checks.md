# FBX export settings and version checks

## Standard static baseline
Roblox's standard Blender-to-Studio FBX workflow documents:
- export only intended selected objects;
- Apply Scaling: FBX Unit Scale;
- Forward: Z Forward;
- Up: Y Up;
- Path Mode: Copy when packaging referenced images;
- Embed Textures where appropriate;
- disable Add Leaf Bones for the standard Roblox workflow;
- disable Bake Animation for static assets.

Blender exporter labels/options can change. Inspect the current exporter UI and Creator Hub guide instead of trusting an old screenshot.

## Static versus animated exports
Static props and animated rigs are different jobs. For animation, identify the intended armature, actions, frame range, and target rig before selecting export options. Do not reuse a static preset blindly.

## Export selection
1. Isolate the deliverable collection.
2. Select intended geometry and required hierarchy objects.
3. Exclude cameras, lights, reference boards, staging meshes, and unused duplicates.
4. Confirm whether empties, armatures, or custom properties are required.
5. Check material and image paths.
6. Save a versioned .blend backup.

## FBX review
Confirm the file exists, the selected object list is correct, images are packaged as intended, animation is included only when needed, and hierarchy matches the handoff plan. A successful file write is not proof of successful Studio import.

## Current references
Use the official Roblox Blender workflow and export requirements. Do not apply accessory, avatar-body, or layered-clothing instructions to ordinary game props without checking the category.
