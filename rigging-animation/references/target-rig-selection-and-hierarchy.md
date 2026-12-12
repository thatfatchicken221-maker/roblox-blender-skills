# Target rig selection and hierarchy

## Select the target first
Choose one path before rigging: rigid mechanical prop; rigid/block character; skinned custom creature/character; or animation for an existing Roblox rig.

A general Blender armature is not automatically a valid R6 or R15 character rig. Use the exact Roblox template and category requirements for avatar work. Use generic rig requirements for ordinary custom meshes.

## Hierarchy plan
Write the intended hierarchy before binding: root, main body, deforming mesh objects, rigid attachments, Blender-only controls, and export-required helpers. Keep control rigs separate from deform/export rigs when they contain unsupported constraints or custom controls.

## Transform and root rules
Roblox's general rigging guidance includes frozen bone/joint transforms, unit scale, zero rotation, a root at the origin, no more than four influences per vertex, and no influence from the Root joint/bone. Check category-specific documentation because avatar rigs can add stricter requirements.

Set the rest pose carefully. Avoid changing the armature's fundamental orientation after skinning without testing.

## Naming and versioning
Use names matching the chosen target template. Keep a mapping note when control names differ from export names. Version the rig before changing hierarchy or bind pose.

## Acceptance
The skeleton matches the intended target; root/transforms meet its specification; rigid attachments follow the correct parent; and the exported hierarchy has been tested in Studio.
