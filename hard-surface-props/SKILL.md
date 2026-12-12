---
name: hard-surface-props
description: Build clean hard-surface Blender assets with controlled topology, bevels, Boolean openings, thickness, shading, and mechanical subassemblies. Use when creating Roblox props such as furniture, appliances, doors, fixtures, vehicles, tools, or machinery.
---

# Hard-Surface Props

## Construction workflow

1. Split the design into functional components: body, base, covers, panels, trim, fittings, seals, and moving subassemblies.
2. Establish a proportion-correct blockout before detailing.
3. Pick a construction method for each feature:
   - Quad loops for controlled rounded shells and deformation-friendly surfaces.
   - Bezier curves for cables, hoses, pipes, and swept trim.
   - Boolean cutters for holes, slots, sockets, and recessed panels.
   - Solidify or designed inner/outer surfaces for visible wall thickness.
   - Separate objects for parts with independent materials, pivots, collision, or replacement.
4. Apply or account for object scale before choosing bevel widths.
5. Use bevel widths based on physical dimensions and desired highlight size; avoid one global bevel value for every part.
6. Inspect Boolean rims and tight corners for pinching, stretched faces, shading breaks, and thin slivers.
7. Keep high-visibility surfaces clean. Hide complex construction only when it cannot be seen or interacted with.
8. Use a neutral broad-light preview to inspect reflections and curvature before presentation lighting.

## Modifier pattern

A typical hard-surface stack is:
1. Design/shape modifiers (Boolean, Mirror, Array, Solidify as required).
2. Bevel.
3. Normal correction such as Weighted Normal where appropriate.

Modifier order depends on the form. Inspect the evaluated mesh; a technically neat stack is not a substitute for a clean result.

## Reusable Blender utilities

- Run `scripts/add_bevel_stack.py` on selected mesh objects to create or update a named Bevel + Weighted Normal modifier stack. Adjust the script's width and segment constants for the asset scale.
- Run `scripts/mesh_audit.py` to report triangle estimates, n-gons, boundary/non-manifold edges, loose geometry, and degenerate faces. The audit is read-only.

## Roblox-specific planning

- Keep the visible render mesh separate from simplified collision geometry when needed.
- Roblox's general mesh guidance uses a limit of 20,000 triangles per individual mesh; specialised avatar categories have their own requirements. Check the current Creator Hub specifications before finalising specialised assets.
- Split material regions into separate MeshParts or use a texture workflow; a Roblox MeshPart uses one material assignment.
- Small details that disappear at gameplay distance are often better represented by normal/roughness texture detail than extra geometry.

## Further resources

- `references/topology-and-bevel-standards.md` — topology choices, bevel diagnosis, smoothing, and collision separation.
- `scripts/add_bevel_stack.py` — repeatable modifier setup.
- `scripts/mesh_audit.py` — read-only mesh diagnostics.

## Completion checklist

- Silhouette remains clean at the intended camera distance.
- Bevels have consistent widths and highlights.
- Boolean openings have clean rims and no obvious shading defects.
- Visible shells have plausible thickness.
- Normals and smooth shading are intentional.
- Moving subassemblies have separate origins and clearance.
- Triangle count and collision complexity suit the asset's gameplay use.
