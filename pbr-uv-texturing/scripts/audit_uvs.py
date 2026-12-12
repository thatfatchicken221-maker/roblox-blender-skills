import bpy

# Read-only UV audit for selected mesh objects.
def main():
    meshes = [o for o in bpy.context.selected_objects if o.type == 'MESH']
    if not meshes:
        raise RuntimeError("Select mesh objects to audit")
    for obj in meshes:
        layers = list(obj.data.uv_layers)
        outside = 0
        min_u = min_v = float('inf')
        max_u = max_v = float('-inf')
        if layers:
            for loop in layers[0].data:
                u, v = loop.uv
                min_u, min_v = min(min_u,u), min(min_v,v)
                max_u, max_v = max(max_u,u), max(max_v,v)
                if u < 0 or u > 1 or v < 0 or v > 1: outside += 1
        print({"object":obj.name,"uv_layer_count":len(layers),"first_uv_layer":layers[0].name if layers else None,"loops_outside_0_1":outside,"uv_bounds":(min_u,min_v,max_u,max_v) if layers else None})

main()
