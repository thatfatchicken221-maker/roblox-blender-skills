ROBLOX + BLENDER SKILL PACK — V3

V3 adds reusable Blender Python utilities and focused technical references to the five existing Agent Skills.

SKILLS
1. reference-first-modeling/
   Reference analysis, proportion planning, and review cameras.
2. hard-surface-props/
   Topology, bevel setup, hard-surface mesh diagnostics.
3. pbr-uv-texturing/
   Starter PBR materials, UV auditing, Roblox texture-map workflow.
4. roblox-export-optimization/
   Read-only preflight report, selected-object FBX export, Studio import acceptance.
5. rigging-animation/
   Mechanical pivot creation, rig/weight audit, animation workflow.

V3 STRUCTURE
Each skill folder contains:
- SKILL.md — concise entry workflow and resource index.
- scripts/ — Blender Python utilities. These are intended to be run from Blender's Text Editor or an appropriate Blender Python context.
- references/ — focused technical guidance loaded when relevant.
- assets/ — reusable templates, where included.

INSTALLATION
Import each of the five skill folders into a skill system that supports Agent Skills directory structure. If the importer accepts only a single SKILL.md text field, the linked scripts and references may not be available; use a directory/ZIP import that preserves the complete folder structure instead.

BLENDER SCRIPTS
The scripts use Blender's bundled Python API and standard library; no third-party Python package installation is intended. Open a script in Blender's Text Editor, review its configuration constants, then Run Script. Audit scripts are read-only. The pivot and export scripts intentionally change the Blender scene or write an export file; read their header comments before running.

ROBLOX VALIDATION
Scripts prepare and inspect the Blender-side asset. They do not replace Roblox Studio import validation. Always inspect the actual Studio result for scale, orientation, material maps, hierarchy, collision, and animation playback.

OFFICIAL DOCUMENTATION
Blender workflow: https://create.roblox.com/docs/art/blender
Importer: https://create.roblox.com/docs/studio/importer
Export requirements: https://create.roblox.com/docs/art/modeling/export-requirements
Texture specifications: https://create.roblox.com/docs/art/modeling/texture-specifications
PBR / SurfaceAppearance: https://create.roblox.com/docs/art/modeling/surface-appearance

V3 is an authored workflow pack, not an official Roblox or Anthropic product. The scripts should be tested against your installed Blender version and representative assets before production use.
