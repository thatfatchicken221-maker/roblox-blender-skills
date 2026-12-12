ROBLOX + BLENDER SKILL PACK — V3

V3 adds reusable Blender Python utilities and focused technical references to the five Agent Skills.

SKILLS AND INCLUDED TOOLS
1. reference-first-modeling/ — reference workflow; scripts/create_review_cameras.py; references/reference-analysis-workflow.md.
2. hard-surface-props/ — scripts/add_bevel_stack.py and mesh_audit.py; references/topology-and-bevel-standards.md.
3. pbr-uv-texturing/ — scripts/create_starter_materials.py and audit_uvs.py; references/roblox-pbr-pipeline.md.
4. roblox-export-optimization/ — scripts/roblox_preflight.py and export_selected_fbx.py; references/studio-import-checklist.md; assets/ASSET_HANDOFF_TEMPLATE.md.
5. rigging-animation/ — scripts/create_mechanical_pivots.py and rig_audit.py; references/rigging-and-animation-workflow.md.

FOLDER STRUCTURE
Each skill contains SKILL.md plus scripts/ and references/. The export skill also includes assets/. Import the full skill directories if the skill manager supports directory-based Agent Skills. Importing only SKILL.md will not install the supporting scripts or references.

USING THE SCRIPTS
Open a script in Blender's Text Editor, inspect its header and configuration, then run it. Audit scripts are read-only. The bevel and starter-material scripts change the scene. The pivot script changes parenting/hierarchy. The FBX export script writes a file to its configured output folder. Back up your .blend file before running scene-changing utilities.

VALIDATION
The scripts assist with Blender-side setup and checks; they do not prove that an asset works in Roblox. Import into Studio and check scale, orientation, materials, hierarchy, pivots, collision, and animation. Triangle and texture limits can vary by asset category and platform updates; consult current Creator Hub specifications.

OFFICIAL DOCUMENTATION
Blender workflow: https://create.roblox.com/docs/art/blender
Importer: https://create.roblox.com/docs/studio/importer
Export requirements: https://create.roblox.com/docs/art/modeling/export-requirements
Texture specifications: https://create.roblox.com/docs/art/modeling/texture-specifications
SurfaceAppearance: https://create.roblox.com/docs/art/modeling/surface-appearance

This is an independently authored workflow pack, not an official Roblox or Anthropic product. The scripts have not been executed across all Blender versions; test them on a copy of a project before production use.
