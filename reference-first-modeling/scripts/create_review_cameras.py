import bpy
from mathutils import Vector

# Select the asset meshes, then run from Blender's Text Editor.
# Creates/replaces four review cameras; does not modify mesh geometry.

CAMERA_NAMES = ["REVIEW_Front", "REVIEW_Side", "REVIEW_Top", "REVIEW_ThreeQuarter"]
MARGIN = 1.8

def bounds_world(objects):
    points = [obj.matrix_world @ Vector(corner) for obj in objects for corner in obj.bound_box]
    if not points:
        raise RuntimeError("Select at least one mesh object")
    mins = Vector(tuple(min(p[i] for p in points) for i in range(3)))
    maxs = Vector(tuple(max(p[i] for p in points) for i in range(3)))
    return mins, maxs

def aim(obj, target):
    obj.rotation_euler = (target - obj.location).to_track_quat('-Z', 'Y').to_euler()

def main():
    meshes = [o for o in bpy.context.selected_objects if o.type == 'MESH']
    if not meshes:
        raise RuntimeError("Select mesh objects before running")
    lo, hi = bounds_world(meshes)
    center = (lo + hi) * 0.5
    size = max((hi - lo).length, 1.0)
    collection = bpy.data.collections.get("REVIEW_CAMERAS")
    if collection is None:
        collection = bpy.data.collections.new("REVIEW_CAMERAS")
        bpy.context.scene.collection.children.link(collection)
    views = [("REVIEW_Front", Vector((0,-1,0))), ("REVIEW_Side", Vector((1,0,0))), ("REVIEW_Top", Vector((0,0,1))), ("REVIEW_ThreeQuarter", Vector((1,-1,0.8)).normalized())]
    for name, direction in views:
        cam_data = bpy.data.cameras.get(name) or bpy.data.cameras.new(name)
        cam = bpy.data.objects.get(name) or bpy.data.objects.new(name, cam_data)
        if cam.name not in collection.objects:
            for c in list(cam.users_collection): c.objects.unlink(cam)
            collection.objects.link(cam)
        cam.data.type = 'ORTHO' if name != "REVIEW_ThreeQuarter" else 'PERSP'
        cam.data.ortho_scale = size * MARGIN
        cam.location = center + direction * size * 2.2
        aim(cam, center)
    print("Created review cameras in REVIEW_CAMERAS. Assign one as the active camera to render a view.")

main()
