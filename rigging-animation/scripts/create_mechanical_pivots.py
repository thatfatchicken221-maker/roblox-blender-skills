import bpy

# SCENE-CHANGING SCRIPT.
# Select mesh parts. Place the 3D Cursor at the intended shared hinge/rotation point.
# Creates one Empty per selected mesh and parents each mesh while preserving world transform.

def main():
    meshes = [o for o in bpy.context.selected_objects if o.type == 'MESH']
    if not meshes:
        raise RuntimeError("Select one or more mesh parts")
    cursor = bpy.context.scene.cursor.location.copy()
    for mesh in meshes:
        world = mesh.matrix_world.copy()
        pivot = bpy.data.objects.new(f"PIVOT_{mesh.name}", None)
        pivot.empty_display_type = 'CIRCLE'
        pivot.empty_display_size = 0.15
        pivot.location = cursor
        bpy.context.collection.objects.link(pivot)
        mesh.parent = pivot
        mesh.matrix_world = world
        print(f"Created pivot {pivot.name} for {mesh.name}")

main()
