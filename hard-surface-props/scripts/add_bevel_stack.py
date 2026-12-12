import bpy

# Select mesh objects. Adjust these defaults for the scale and design of the asset.
BEVEL_WIDTH = 0.01
BEVEL_SEGMENTS = 3
ANGLE_LIMIT_DEGREES = 30.0

def main():
    meshes = [o for o in bpy.context.selected_objects if o.type == 'MESH']
    if not meshes:
        raise RuntimeError("Select one or more mesh objects")
    for obj in meshes:
        bevel = obj.modifiers.get("SKILL_Bevel") or obj.modifiers.new("SKILL_Bevel", 'BEVEL')
        bevel.width = BEVEL_WIDTH
        bevel.segments = BEVEL_SEGMENTS
        bevel.limit_method = 'ANGLE'
        bevel.angle_limit = ANGLE_LIMIT_DEGREES * 0.017453292519943295
        bevel.harden_normals = True
        normal = obj.modifiers.get("SKILL_WeightedNormal") or obj.modifiers.new("SKILL_WeightedNormal", 'WEIGHTED_NORMAL')
        if hasattr(normal, "keep_sharp"):
            normal.keep_sharp = True
        print(f"Configured bevel/normal modifiers: {obj.name}")

main()
