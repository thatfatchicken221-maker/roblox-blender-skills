---
name: roblox-blender-export-optimization
description: Blender-to-Roblox export preparation covering scale, axis conversion, FBX/glTF selection, mesh budgets, textures, collision, and Studio importer checks.
---

# Roblox Export & Optimisation — V2

## Supported model formats
Roblox Studio 3D Importer supports:
- FBX (.fbx)
- glTF (.gltf / .glb)
- OBJ (.obj)

FBX and glTF support multiple mesh objects and hierarchies, basic/PBR textures, rigs, and animation data. OBJ is suited to simpler static geometry when its feature limits are acceptable.

Choose FBX as a common interchange format for hierarchies, rigs, skinning, and animation. Choose glTF when its PBR packaging and hierarchy behaviour fit the asset. Inspect the imported hierarchy because glTF and FBX may create different Explorer structures.

## Blender project configuration
Roblox's Blender guide recommends:
- Unit System: None.
- Rotation: Degrees.
- A consistent model scale based on studs.

Blender uses Z-up while Studio uses Y-up. Keep a written scale reference in the scene and include a Roblox character proxy during modelling.

## FBX export settings for Studio
The current Roblox Blender workflow specifies:
- Export only selected objects.
- Apply Scalings: FBX Unit Scale.
- Forward: Z Forward.
- Up: Y Up.

For texture packaging, set Path Mode to Copy and enable Embed Textures when suitable for the asset. For static props, disable animation baking. For animated rigs, use the animation export workflow and the appropriate armature settings.

When importing into Studio, use the current Importer transform settings: World Forward Front, World Up Top, and Scale Unit Stud as applicable to the Blender source setup. Check the import preview for scale and orientation before committing.

## Pre-export scene cleanup
1. Save a versioned Blender source file.
2. Select the export collection only.
3. Remove unneeded cameras, lights, reference images, and staging geometry from the export selection.
4. Evaluate or apply modifiers where the export format requires final geometry.
5. Check object names and hierarchy.
6. Check transforms and pivot placement.
7. Remove loose, duplicate, hidden, or accidental mesh geometry.
8. Check normals, triangulation, and mesh thickness.
9. Check UV coordinates and texture assignments.
10. Include the intended texture files or embed them.
11. Create collision proxies for complex visual meshes.
12. Export to a dedicated folder.

## Blender preflight script
~~~python
import bpy

def roblox_asset_preflight():
    results = []
    for obj in bpy.context.scene.objects:
        if obj.type != "MESH":
            continue

        triangles = sum(max(0, len(poly.vertices) - 2) for poly in obj.data.polygons)
        results.append({
            "name": obj.name,
            "triangles_estimate": triangles,
            "dimensions": tuple(round(v, 4) for v in obj.dimensions),
            "uv_layers": len(obj.data.uv_layers),
            "material_slots": len(obj.material_slots),
            "scale": tuple(round(v, 4) for v in obj.scale),
        })

    for item in results:
        print(item)
    return results
~~~

The report is a preflight aid. Inspect unusual values and the final mesh visually.

## Mesh budgets and geometry
Current general Roblox mesh guidance sets a maximum of 20,000 triangles per individual mesh. Avatar items have their own category-specific geometry requirements. General geometry guidance also requires watertight geometry, volume, and quads where practical.

Optimisation priorities:
1. Preserve the silhouette.
2. Preserve curved highlight paths.
3. Preserve important openings and intersections.
4. Remove hidden surfaces that cannot be seen or interacted with.
5. Reduce internal geometry and tiny details that do not survive gameplay scale.
6. Reuse common meshes and textures for repeated props.
7. Split large assets according to current size and import requirements.

## Collision planning
Choose collision geometry based on use:
- Box for simple rectangular props.
- Hull for convex forms.
- Default or a more detailed collision option for concave forms that need it.
- PreciseConvexDecomposition for complex interactions where its cost is justified.
- Separate invisible proxy parts for highly detailed or hollow props.

Visual detail and collision detail are separate deliverables. A realistic toilet bowl, chair, or machine cavity will often need a simpler player-contact shape.

## Studio import acceptance checklist
1. Open File > Import in Studio.
2. Select the FBX, glTF, or OBJ file.
3. Review import warnings and the preview.
4. Check scale and orientation.
5. Check hierarchy and object names in Explorer.
6. Check materials and texture loading.
7. Check pivots and movement for assembled parts.
8. Check collision and player contact in Play mode.
9. Inspect at avatar eye height and the intended camera distance.
10. Save the import settings and known limitations in the handoff note.

## Delivery package
- Editable Blender source.
- Export file.
- Texture maps.
- Collision geometry or proxy components when needed.
- Preview images.
- Asset sheet with scale, hierarchy, triangle counts, maps, collision method, and import observations.

## Official references
- Blender workflow: https://create.roblox.com/docs/art/blender
- Importer: https://create.roblox.com/docs/studio/importer
- Geometry specifications: https://create.roblox.com/docs/art/modeling/specifications
- Export requirements: https://create.roblox.com/docs/art/modeling/export-requirements
