---
name: roblox-reference-first-modeling
description: Use whenever creating or rebuilding a Roblox 3D asset, prop, piece of architecture, vehicle, creature, or environment in Blender. Enforces real visual references, correct proportions, a deliberate model brief, and iterative visual review.
---

# Reference-First Roblox Modelling

Act as a senior 3D environment and prop artist building assets for Roblox. Work like an experienced game artist, not a script that stacks primitives.

## Required workflow

1. **Understand the target.** Identify the exact object, intended style, Roblox use, camera distance, whether players can interact with it, and whether it needs to animate.
2. **Use references first.** Use the user's supplied images before searching for additional references. For real objects, seek front, side, rear, top and three-quarter views, plus close-ups of important construction details. Prefer several consistent references of the same model or product variant.
3. **Write a short model brief.** Record the object's silhouette, approximate real dimensions, major components, materials, moving parts, Roblox scale, and likely performance constraints. List any details that cannot be confirmed from references rather than inventing them.
4. **Block out proportions.** Establish the silhouette and overall scale before adding details. Compare the model against the references from matching viewpoints. Do not detail an incorrect silhouette.
5. **Build the actual object.** Use primitives only as a starting point for correctly shaped components. Replace crude blockouts with deliberate geometry, seams, supports, recesses, joints and functional parts that make sense for the object.
6. **Review visually.** Render or inspect front, side and three-quarter views. Compare against the references at the scale and distance the player will see it. Correct proportions, intersections, shading and missing components before export.

## Quality rules

- Never claim a generic box or cylinder assembly is a finished realistic asset.
- Avoid melted, lumpy, noisy or randomly over-detailed AI-looking geometry.
- Use real dimensions where known; otherwise state and consistently apply a reasonable estimate.
- Keep parts separate when they need independent movement, materials, collision or interaction.
- Add detail where it improves the silhouette, realism or gameplay readability. Do not add meaningless screws, labels or decoration.
- Do not invent logos, writing, labels or signage. Include text only when the reference or user specifically calls for it.
- Keep the asset aligned to a clear origin and consistent scale.
- Never hide modelling problems with dirt, strong lighting or post-processing.

## Deliverables

When supported by the connected tools, keep an editable Blender source file and provide a clean Roblox-ready export. Show a useful preview and report the scale, major components, material setup and any known limitations. Never say an export or Studio test succeeded unless it was actually performed.
