# Texture baking workflow and artifact diagnosis

## High-to-low purpose
Bake high-detail information onto a lower-cost game mesh when the detail is cheaper in a texture than in geometry. Keep source and target meshes aligned and use clear naming.

## Bake preparation
1. Finalize the target UV layout.
2. Assign the active bake image to the correct Image Texture node for each target material.
3. Check transforms and normals.
4. Confirm no unintended UV overlaps where unique maps are required.
5. Set a cage or ray distance that captures the source without projecting unrelated nearby parts.
6. Run a small test region before baking the full asset.

## Map review
- **Normal:** inspect under neutral light and confirm the intended tangent-space orientation. Roblox documents OpenGL tangent-space normals.
- **AO:** optional; avoid harsh shadows that fight runtime lighting.
- **Curvature/masks:** useful authoring aids, but do not assume every generated mask is a supported Roblox SurfaceAppearance channel.
- **Albedo:** do not bake strong lighting into colour unless the style intentionally uses baked lighting.

## Diagnose defects
**Ray misses:** adjust cage shape or ray distance carefully; excessive distance can capture the wrong surface.

**Wavy normal response:** inspect triangulation, smoothing, low-poly normals, tangent basis, and normal convention.

**Seam lines:** check UV padding, cage projection at island borders, and texture dilation.

**Dark spikes:** inspect intersecting source surfaces, inverted faces, and projection rays.

**Blurred maps:** check image dimensions, UV density, bake settings, and downstream resampling.

**Unexpected colour:** inspect colour-space interpretation and image-node setup; data maps are not display-colour images.

## Final inspection
Review each map independently and on the final material. Save the source .blend, target mesh, bake images, map names, resolution, and known artifacts. Import into Studio before calling the material finished.
