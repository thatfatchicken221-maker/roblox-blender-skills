import bpy
import os

# SCENE-CHANGING / FILE-WRITING SCRIPT.
# Review OUTPUT_DIR before running. Select only intended export objects.
OUTPUT_DIR = bpy.path.abspath("//exports")
OUTPUT_NAME = "roblox_asset.fbx"

def main():
    selected = list(bpy.context.selected_objects)
    if not selected:
        raise RuntimeError("Select intended export objects")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    filepath = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    bpy.ops.export_scene.fbx(
        filepath=filepath,
        use_selection=True,
        apply_scale_options='FBX_SCALE_UNITS',
        axis_forward='Z',
        axis_up='Y',
        path_mode='COPY',
        embed_textures=True,
        add_leaf_bones=False,
        bake_anim=False,
    )
    print(f"FBX export written: {filepath}")

main()
