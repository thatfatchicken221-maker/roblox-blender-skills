---
name: hard-surface-props
description: Build production-ready Blender hard-surface props with clean topology, controlled bevels, Booleans, thickness, normals, subassemblies, and mesh diagnostics. Use for appliances, furniture, fixtures, doors, machinery, vehicles, and tools made for Roblox.
---

# Hard-Surface Props — V4.0

This skill contains its reusable Blender utilities as Python code blocks, so Markdown-only importers keep the full instructions and tools.

## Production workflow

1. Break the reference into functional components: main body, shell, base, covers, panels, trim, fittings, seals, and moving subassemblies.
2. Match the silhouette and proportions before topology polish.
3. Pick the simplest reliable method for each form:
   - Quad loops for controlled shells and deformation.
   - Bezier curves for pipes, hoses, cables, and swept trim.
   - Boolean cutters for holes, sockets, slots, and recessed panels.
   - Solidify or designed inner/outer surfaces for visible wall thickness.
   - Separate objects for independent materials, pivots, collision, or replacement.
4. Apply or account for object scale before choosing bevel widths.
5. Use a bevel width based on physical dimensions and intended highlight size. Avoid a universal bevel value for every asset.
6. Inspect Boolean rims for pinching, sliver faces, shading breaks, and thin unsupported surfaces.
7. Inspect broad panels under neutral, broad lighting. Rotate the light and model; a single attractive view can conceal defects.
8. Separate render geometry from collision proxies when high visual detail is not needed for player contact.
9. Review close-up and gameplay-distance views.

## Topology rules

- Quads are useful for predictable edge flow, subdivision, and deformation.
- Triangles are valid in final game meshes; avoid placing them where they create visible shading artefacts.
- N-gons can be acceptable on flat, non-deforming surfaces when triangulation is predictable. Avoid fragile concave n-gons across curved surfaces.
- A boundary edge is not automatically a defect; an open sheet can be intentional.
- Non-manifold edges, loose geometry, and degenerate faces require inspection, not blind automatic deletion.
- Keep the silhouette and highlight paths clean; do not add loops just to increase polygon count.

## Utility A — add a non-destructive bevel and normal stack

Select mesh objects and run this in Blender's Text Editor. Change BEVEL_WIDTH to suit the scene's scale. The script updates only modifiers with the names shown; it does not apply them.

~~~python
import bpy
import math

BEVEL_WIDTH = 0.01
BEVEL_SEGMENTS = 3
ANGLE_LIMIT_DEGREES = 30.0

def main():
    meshes = [
        obj for obj in bpy.context.selected_objects
        if obj.type == "MESH"
    ]
    if not meshes:
        raise RuntimeError("Select one or more mesh objects.")

    for obj in meshes:
        bevel = obj.modifiers.get("SKILL_Bevel")
        if bevel is None:
            bevel = obj.modifiers.new("SKILL_Bevel", "BEVEL")

        bevel.width = max(0.0, float(BEVEL_WIDTH))
        bevel.segments = max(1, int(BEVEL_SEGMENTS))
        bevel.limit_method = "ANGLE"
        bevel.angle_limit = math.radians(ANGLE_LIMIT_DEGREES)
        bevel.harden_normals = True

        weighted = obj.modifiers.get("SKILL_WeightedNormal")
        if weighted is None:
            weighted = obj.modifiers.new(
                "SKILL_WeightedNormal", "WEIGHTED_NORMAL"
            )
        if hasattr(weighted, "keep_sharp"):
            weighted.keep_sharp = True

        print("Configured bevel/normal modifiers:", obj.name)

main()
~~~

## Utility B — read-only mesh audit

Select mesh objects and run the following. It reports counts and common warning indicators. It does not repair or delete geometry. Interpret boundary edges in the context of the intended mesh.

~~~python
import bpy
import bmesh

def main():
    meshes = [
        obj for obj in bpy.context.selected_objects
        if obj.type == "MESH"
    ]
    if not meshes:
        raise RuntimeError("Select mesh objects to audit.")

    for obj in meshes:
        if obj.mode != "OBJECT":
            raise RuntimeError(
                "Switch selected meshes to Object Mode before auditing."
            )

        bm = bmesh.new()
        try:
            bm.from_mesh(obj.data)
            boundary = sum(1 for edge in bm.edges if edge.is_boundary)
            nonmanifold = sum(1 for edge in bm.edges if not edge.is_manifold)
            loose_vertices = sum(1 for vert in bm.verts if not vert.link_edges)
            loose_edges = sum(1 for edge in bm.edges if not edge.link_faces)
            degenerate_faces = sum(
                1 for face in bm.faces if face.calc_area() < 1e-12
            )
            triangle_estimate = sum(
                max(0, len(poly.vertices) - 2)
                for poly in obj.data.polygons
            )
            ngons = sum(
                1 for poly in obj.data.polygons if len(poly.vertices) > 4
            )
            print({
                "object": obj.name,
                "vertices": len(bm.verts),
                "edges": len(bm.edges),
                "faces": len(bm.faces),
                "triangle_estimate": triangle_estimate,
                "ngons": ngons,
                "boundary_edges": boundary,
                "nonmanifold_edges": nonmanifold,
                "loose_vertices": loose_vertices,
                "loose_edges": loose_edges,
                "degenerate_faces": degenerate_faces,
            })
        finally:
            bm.free()

main()
~~~

## Roblox-specific constraints

For ordinary general-purpose MeshParts, use the current Creator Hub geometry specifications; the general 20,000-triangle guidance is per individual mesh, not a guarantee for every specialised avatar category. Check the category-specific rules before publishing avatar assets. A MeshPart should not be assumed to support multiple independent material slots as a normal Blender render would; plan material splits or texture maps intentionally.

## Quality checklist

- Silhouette remains clean at game distance.
- Bevels have consistent highlights and no overlapping-width artefacts.
- Boolean rims and tight corners have been inspected.
- Visible shells have plausible wall thickness.
- Normals and smoothing are intentional.
- No unexplained loose or degenerate geometry remains.
- Moving parts have independent pivots and adequate clearance.
- Render and collision geometry are designed for their separate purposes.

## V4.0 supporting reference library

Read the relevant guides below when the task reaches that stage. These are detailed working references, not a requirement to load every document for every asset.

- `topology-and-bevel-standards.md`
- `boolean-hard-surface-and-cutter-design.md`
- `bevel-normal-and-shading-diagnostics.md`
- `production-topology-and-mesh-cleanup.md`
- `pivots-clearance-and-assembly-planning.md`

**Production rule:** Do not claim an asset has passed a Blender audit, Roblox import, Studio playback, or performance test unless that check was actually run and its result was inspected.