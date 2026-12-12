# Studio import troubleshooting and acceptance

## Use the Importer preview
Import through the current Roblox Studio 3D Importer. Read warnings and inspect the preview before committing. A clean Blender scene or successful FBX write does not prove Studio accepted every feature.

## Symptom-to-cause guide
**Wrong size:** review scene convention, object transforms, FBX Apply Scaling, and Studio Scale Unit as one pipeline. Retest with a known-size proxy instead of stacking scale fixes.

**Wrong orientation:** verify Blender forward/up axes and Studio World Forward/World Up together.

**Unexpected placement:** inspect origins, parent transforms, and whether Insert Using Scene Position is appropriate.

**Missing maps:** check image paths, packing, supported formats, UV assignment, and material setup.

**Unexpected hierarchy:** check export selection, parent-child structure, and importer grouping.

**Moving parts fail:** review origins, pivots, hierarchy, and whether Studio constraints/scripts are needed.

**Collision feels wrong:** simplify or reshape proxies and retest with a player character.

**Animation missing:** verify armature selection, action range, leaf-bone setting, animation options, and target rig.

## Acceptance gates
A normal game prop passes when dimensions/orientation are correct; hierarchy/names are understandable; textures are acceptable; pivots behave as intended; collision works in Play mode; and unexplained warnings are resolved. Specialised avatar assets need their official category validation too.

## Record the result
Save asset name/version, Blender version, Studio test date, warnings, accepted settings, texture status, collision approach, and known limitations. Never report “Studio tested” unless import and in-experience checks were actually performed.
