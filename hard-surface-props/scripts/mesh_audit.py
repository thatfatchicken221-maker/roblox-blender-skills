import bpy
import bmesh

# Read-only audit of selected mesh objects. Does not change mesh data.

def main():
    meshes = [o for o in bpy.context.selected_objects if o.type == 'MESH']
    if not meshes:
        raise RuntimeError("Select mesh objects to audit")
    for obj in meshes:
        bm = bmesh.new()
        bm.from_mesh(obj.data)
        boundary = sum(1 for e in bm.edges if e.is_boundary)
        nonmanifold = sum(1 for e in bm.edges if not e.is_manifold)
        loose_verts = sum(1 for v in bm.verts if not v.link_edges)
        loose_edges = sum(1 for e in bm.edges if not e.link_faces)
        degenerate = sum(1 for f in bm.faces if f.calc_area() < 1e-12)
        bm.free()
        tris = sum(max(0, len(p.vertices)-2) for p in obj.data.polygons)
        ngons = sum(1 for p in obj.data.polygons if len(p.vertices) > 4)
        print({"object":obj.name,"vertices":len(obj.data.vertices),"edges":len(obj.data.edges),"faces":len(obj.data.polygons),"triangle_estimate":tris,"ngons":ngons,"boundary_edges":boundary,"nonmanifold_edges":nonmanifold,"loose_vertices":loose_verts,"loose_edges":loose_edges,"degenerate_faces":degenerate})

main()
