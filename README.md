# Roblox Blender Production Suite V3.1

**Official pack name: Roblox Blender Production Suite V3.1 (RBPS V3.1).**  
**Exactly five skills. Markdown-only edition for RoPilot.**

V3.1 fixes the Markdown-only importer limitation. Each skill's workflow and reusable Blender Python utilities are embedded directly inside its SKILL.md as fenced Markdown code blocks. The importer no longer needs to load separate Python files.

## The five skills

1. **reference-first-modeling** — reference analysis, proportion planning, blockout, review cameras.
2. **hard-surface-props** — hard-surface construction, bevel workflow, mesh diagnostics.
3. **pbr-uv-texturing** — PBR materials, UV checks, texture-map preparation.
4. **roblox-export-optimization** — preflight, FBX export, Studio import validation.
5. **rigging-animation** — mechanical pivots, rig diagnostics, animation planning.

## RoPilot import

Import the five skill folders from this repository. The importer should detect five SKILL.md files. The Python utilities are fenced code blocks inside those Markdown files, so the importer will not discard them as non-Markdown files.

The additional references directory contains optional Markdown guides. If RoPilot imports only each main SKILL.md, the five core workflows and code examples are still self-contained.

## Running the embedded Blender code

The code blocks are Python source written inside Markdown; they do not execute merely by being imported. Ask Claude to create a Python script from the relevant code block, or paste it into Blender's Text Editor and run it. Blender must be installed and the code must execute in Blender's Python environment. A skill does not itself grant Blender control or prove that a script has run.

Read the notes before running. Audit scripts are read-only. Other utilities can add cameras, modifiers, materials, or pivots, or write an FBX file. Save a backup copy of the .blend project before running scene-changing utilities.

## Roblox validation

Blender-side tools do not replace Studio import testing. Inspect the actual result for scale, orientation, materials, hierarchy, pivots, collision, and animation. Check current category-specific Creator Hub specifications before publishing.

## Official technical references

- [Roblox Blender workflow](https://create.roblox.com/docs/art/blender)
- [Roblox export requirements](https://create.roblox.com/docs/art/modeling/export-requirements)
- [Roblox texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications)
- [Roblox SurfaceAppearance](https://create.roblox.com/docs/art/modeling/surface-appearance)
- [Blender FBX exporter API](https://docs.blender.org/api/current/bpy.ops.export_scene.html)

This pack is independently authored, not an official Roblox, Blender, or Anthropic product. Its code has not been run against every Blender version; test on a duplicate project before production use.
