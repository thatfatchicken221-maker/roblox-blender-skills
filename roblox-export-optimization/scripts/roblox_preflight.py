import bpy

# Read-only preflight report. Select the intended export meshes first.
TRIANGLE_GUIDE_PER_MESH = 20000

def main():
    objects = [o for o in bpy.context.selected_objects if o.type == 'MESH']
    if not objects:
        raise RuntimeError("Select intended export mesh objects")
    total = 0
    for obj in objects:
        tris = sum(max(0,len(p.vertices)-2) for p in obj.data.polygons)
        total += tris
        uv_count = len(obj.data.uv_layers)
        mats = [slot.material.name if slot.material else None for slot in obj.material_slots]
        issues = []
        if tris > TRIANGLE_GUIDE_PER_MESH: issues.append("over general 20k triangle guidance; check asset category/current specs")
        if uv_count == 0: issues.append("missing UV map")
        if any(m is None for m in mats): issues.append("empty material slot")
        if any(abs(v-1.0)>1e-4 for v in obj.scale): issues.append("non-unit object scale; review intended export pipeline")
        print({"object":obj.name,"triangles_estimate":tris,"dimensions":tuple(round(v,4) for v in obj.dimensions),"scale":tuple(round(v,4) for v in obj.scale),"uv_layers":uv_count,"materials":mats,"issues":issues})
    print({"selected_mesh_count":len(objects),"total_triangle_estimate":total,"note":"Read-only estimate; inspect Studio import and current category-specific requirements."})

main()
