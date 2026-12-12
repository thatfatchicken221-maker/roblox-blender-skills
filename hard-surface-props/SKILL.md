---
name: roblox-hard-surface-props
description: Detailed hard-surface prop construction in Blender for Roblox, including component design, topology, bevels, Booleans, normals, pivots, and mesh diagnostics.
---

# Hard-Surface Props for Roblox — V2

## Construction plan
Break the object into manufacturing-style components:
- Main housing or body.
- Structural base and supports.
- Covers, panels, doors, lids, and trim.
- Handles, controls, fittings, and fasteners.
- Seals, rubber, glass, and soft material inserts.
- Moving components and their hinge/rotation axes.

Record the component name, dimensions, material, pivot, and whether it needs independent collision.

## Shape construction
### Quad-based mesh modelling
Use loops and supporting geometry for rounded housings, shells, and complex hard-surface contours. Place loops around silhouette changes, openings, and curvature transitions. Keep broad surfaces planar and use enough segments for curved highlights at the intended camera distance.

### Curves
Use Bezier curves for hoses, cables, pipes, rounded trim, and constant-section profiles. Control handle type and bevel depth; convert to mesh when the export workflow or mesh editing requires it.

### Boolean openings
Use Boolean cutters for sockets, slots, holes, recessed panels, and complex cut-outs. Apply consistent cutter dimensions and inspect the resulting rim. Add supporting bevel geometry where highlights reveal pinching. Clean topology around high-visibility Boolean regions.

### Thickness and shell design
Give visible shells real wall thickness. Use Solidify or designed inner/outer surfaces for thin covers and panels. Keep open edges intentional and close volumes where a solid mesh is required by the target workflow.

## Bevel and shading workflow
1. Apply or account for object scale before setting bevel width.
2. Choose width based on physical scale, not a universal value.
3. Use angle-limited bevels for machined edges and explicit bevel weights where selected edges need different treatment.
4. Use a small number of segments for small edge radii and more only where the silhouette visibly requires it.
5. Use Auto Smooth / current Blender smoothing workflow and Weighted Normal where appropriate.
6. Inspect broad flat panels, tight corners, Boolean intersections, and curved reflection paths under a neutral light rig.

## Blender Python: reusable bevel helper
~~~python
import bpy

def add_bevel_and_normals(obj, width=0.015, segments=3, angle=0.523599):
    if obj is None or obj.type != "MESH":
        raise TypeError("A mesh object is required")

    bevel = obj.modifiers.get("PROP_Bevel")
    if bevel is None:
        bevel = obj.modifiers.new("PROP_Bevel", "BEVEL")

    bevel.width = max(0.0, float(width))
    bevel.segments = max(1, int(segments))
    bevel.limit_method = "ANGLE"
    bevel.angle_limit = float(angle)
    bevel.harden_normals = True

    weighted = obj.modifiers.get("PROP_WeightedNormals")
    if weighted is None:
        weighted = obj.modifiers.new("PROP_WeightedNormals", "WEIGHTED_NORMAL")

    if hasattr(weighted, "keep_sharp"):
        weighted.keep_sharp = True

    return bevel, weighted
~~~

## Mesh diagnostics
Use Blender's mesh data and BMesh to inspect:
- Vertex, edge, polygon, and triangle counts.
- Boundary and non-manifold edges.
- Loose vertices and edges.
- Degenerate faces.
- Duplicate/overlapping geometry.
- Face orientation and normal consistency.

A non-manifold edge is not automatically an error on an open sheet. Review the asset's intended construction before repair.

## Pivot and hierarchy design
- Put a hinge object's origin on the hinge axis.
- Put a rotating part's origin on its rotation axis.
- Keep a stable root object for placement in Studio.
- Use descriptive parent-child relationships.
- Keep moving subassemblies separate from static geometry.
- Test the complete motion arc for self-intersections and clearance.

Suggested names: Prop_Root, Main_Body, Lid, Seat, Hinge_Left, Hinge_Right, Collision_Main.

## Roblox mesh planning
- Use detailed visible geometry for the render mesh.
- Use simpler collision geometry for player movement and interaction.
- Treat cavities, thin rims, and small gaps as separate visual and collision design problems.
- Use separate mesh objects when parts require different pivots or independently tuned material appearance.
- Keep each general mesh within the current Roblox triangle budget. Current general mesh guidance specifies a maximum of 20,000 triangles per individual mesh; avatar categories have separate limits.
- Keep topology in quads where practical and ensure solid volumes have thickness.

## Prop QA pass
Inspect the object in front, side, top, and three-quarter views. Check silhouette, bevel continuity, Boolean rims, shading, normals, pivots, and collisions. Review at both close-up and gameplay scale.
