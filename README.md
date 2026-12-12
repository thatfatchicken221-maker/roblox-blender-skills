# Roblox Blender Production Suite V4.0

**Official pack name: Roblox Blender Production Suite V4.0 (RBPS V4.0).**  
**Exactly five skills. Markdown-only edition for RoPilot.**  
**24 skill-local reference documents: five references in four skills and four in roblox-export-optimization.**

V4.0 expands the supporting production library while preserving the five original skills and their embedded Blender Python utilities. Each skill contains one `SKILL.md` plus focused Markdown references in its own `references/` folder. The four standard skills have five references each; `roblox-export-optimization` has four consolidated references. Python examples remain inside Markdown code blocks so Markdown-only importers do not discard them as separate script files.

## The five skills

| Skill | Responsibility |
|---|---|
| `reference-first-modeling` | Interpret supplied references, establish scale, block out proportions, compare views, and organize review scenes. |
| `hard-surface-props` | Construct props with Booleans, controlled bevels, deliberate topology, shading diagnostics, and moving assemblies. |
| `pbr-uv-texturing` | Author PBR materials, UV layouts, bake maps, texture budgets, and Studio-validated materials. |
| `roblox-export-optimization` | Prepare scale/origins, FBX export, collision, geometry budgets, and Studio import acceptance. |
| `rigging-animation` | Select target rigs, build mechanical pivots, review weights, design clips, and validate animation export. |

## RoPilot import

Import the five skill folders from this repository. Expected structure: five `SKILL.md` files; four skills have five nested references each, while `roblox-export-optimization` has four. Verify the export skill shows four references in the importer.

Some importers may expose the main `SKILL.md` but not automatically load every nested reference into every task. The skill instructions list the supporting files; have the agent open the relevant guides when needed. Do not assume a reference was read merely because it exists.

## Embedded Blender Python

Code blocks are Python source written inside Markdown; they do not execute merely by importing a skill. Ask the agent to create a Python script from the relevant block, or paste it into Blender's Text Editor and run it. Blender must be installed and code must execute in Blender's Python environment. A skill does not itself grant Blender control or prove that a script has run.

Read script notes before running. Audit scripts are intended to be read-only. Other utilities can add cameras, modifiers, materials, or pivots, or write an FBX file. Save a backup of the .blend project before running scene-changing utilities.

## Roblox validation

The pack provides workflows and checklists, not an official validator. Blender-side checks do not replace Roblox Studio import and Play-mode testing. Inspect scale, orientation, hierarchy, materials, pivots, collision, and animation in Studio. Use current category-specific Creator Hub specifications before publishing; avatar items and character bodies can have stricter requirements than ordinary game props.

## Official technical references

- [Roblox Blender workflow](https://create.roblox.com/docs/art/blender)
- [Roblox general mesh specifications](https://create.roblox.com/docs/art/modeling/specifications)
- [Roblox export requirements](https://create.roblox.com/docs/art/modeling/export-requirements)
- [Roblox texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications)
- [Roblox SurfaceAppearance](https://create.roblox.com/docs/art/modeling/surface-appearance)
- [Blender FBX exporter API](https://docs.blender.org/api/current/bpy.ops.export_scene.html)

This independently authored pack is not an official Roblox, Blender, or Anthropic product. Its scripts have not been executed against every Blender version. Test on a duplicate project and verify the result in Studio before production use.
