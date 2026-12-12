import bpy

# Creates or updates three editable preview materials. Values are starting points only.
PRESETS = {
    "SKILL_GlazedCeramic": ((0.88,0.90,0.92,1.0), 0.18, 0.0),
    "SKILL_BrushedMetal": ((0.55,0.58,0.62,1.0), 0.32, 1.0),
    "SKILL_Rubber": ((0.035,0.04,0.045,1.0), 0.82, 0.0),
}

def main():
    for name, (color, roughness, metallic) in PRESETS.items():
        mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
        mat.use_nodes = True
        shader = next((n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if shader is None:
            raise RuntimeError(f"Principled BSDF missing in {name}")
        shader.inputs['Base Color'].default_value = color
        shader.inputs['Roughness'].default_value = roughness
        shader.inputs['Metallic'].default_value = metallic
        print(f"Created/updated {name}")

main()
