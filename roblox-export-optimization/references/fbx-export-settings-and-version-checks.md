# FBX export settings and version checks

## Ordinary static mesh baseline

Follow Roblox Creator Hub's current Blender export workflow. For a typical static prop:
1. Save a versioned `.blend` source.
2. Remove or exclude cameras, lights, mannequins, reference boards, and unused objects.
3. In Blender FBX export, enable **Limit to Selected Objects**.
4. Set **Apply Scalings** to **FBX Unit Scale**.
5. Set **Forward** to **Z Forward** and **Up** to **Y Up**.
6. Set **Path Mode** to **Copy** and enable **Embed Textures** when the asset needs its image textures packaged.
7. Disable **Add Leaf Bones**.
8. Disable **Bake Animation** for static assets.
9. Export, then inspect the resulting file and import it into Studio.

The exact UI arrangement can change between Blender versions. Check the live export panel instead of relying on an old screenshot.

## Scale: use one pipeline

Roblox documents FBX Unit Scale as the recommended method for preserving scale. Keep other scale values at their defaults unless the project deliberately uses another documented pipeline. Alternatives include setting FBX export scale to 0.01 or setting Blender Scene Unit Scale to 0.01, but these alternatives should not be stacked with FBX Unit Scale. They can also affect round-tripping to other tools.

For a shared team pipeline, choose one method, create a known-size test object, import it to Studio, compare dimensions, and write down the accepted settings.

## Static versus animated export

Static meshes and animated rigs are different deliverables:
- Static preset: no animation bake, no armature export, no leaf bones.
- Rigged/animated asset: select the intended armature and mesh hierarchy, set the exact action/frame range, preserve the required rig data, and follow the target category's current Roblox export instructions.

Do not use the static export utility for rigs, avatar bodies, rigid accessories, or layered accessories.

## Selection and hierarchy

Before export:
- isolate the deliverable collection;
- select the intended meshes and only the required helper objects;
- check parent-child relationships and object names;
- confirm pivots and origins;
- inspect modifiers, normals, UV maps, materials, and image paths;
- ensure hidden or disabled objects are not accidentally included.

## Post-export review

Confirm that the FBX exists and is non-empty. Then import it through Studio's 3D Importer. A successful Blender export only proves a file was written; it does not prove correct scale, hierarchy, materials, collision, or Studio compatibility.

## Official references

- Roblox Blender workflow: https://create.roblox.com/docs/art/blender
- Roblox export requirements: https://create.roblox.com/docs/art/modeling/export-requirements
- Roblox general modeling specifications: https://create.roblox.com/docs/art/modeling/specifications
- Blender FBX exporter API: https://docs.blender.org/api/current/bpy.ops.export_scene.html
