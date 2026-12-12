import bpy

# Read-only audit of selected armatures and selected mesh vertex groups.
def main():
    selected = list(bpy.context.selected_objects)
    rigs = [o for o in selected if o.type == 'ARMATURE']
    meshes = [o for o in selected if o.type == 'MESH']
    for rig in rigs:
        bones = [b.name for b in rig.data.bones]
        print({"armature":rig.name,"bone_count":len(bones),"bones":bones,"actions":[a.name for a in bpy.data.actions]})
    for mesh in meshes:
        groups = {g.name for g in mesh.vertex_groups}
        armature_mods = [m for m in mesh.modifiers if m.type == 'ARMATURE']
        unweighted = 0
        for vertex in mesh.data.vertices:
            if not vertex.groups: unweighted += 1
        print({"mesh":mesh.name,"vertex_count":len(mesh.data.vertices),"vertex_groups":sorted(groups),"unweighted_vertices":unweighted,"armature_modifiers":[m.object.name if m.object else None for m in armature_mods],"groups_missing_from_selected_rigs":sorted(groups-set(b.name for r in rigs for b in r.data.bones)) if rigs else "select armature to compare"})

main()
