# PBR material authoring and map conventions

## Describe the real surface
Start from the visible material and finish, not an adjective such as “shiny”. Painted metal, bare metal, plastic-coated surfaces, and rubber can contain similar underlying materials but need different visible responses.

## SurfaceAppearance map roles
Roblox documents these map types:
- **Colour/albedo:** RGB surface colour.
- **Normal:** RGB tangent-space normal, OpenGL convention.
- **Roughness:** grayscale roughness.
- **Metalness:** grayscale metal response.
- **Emissive mask:** grayscale mask for emissive contribution.

Treat normal, roughness, metalness, and mask images as data in Blender, not ordinary display colour. Use current Creator Hub specifications for channel, file, and resolution requirements.

## Authoring sequence
1. Find a visual reference for the surface finish.
2. Establish base colour and broad roughness response.
3. Add normal detail only where it reads at the target distance.
4. Use metalness for metallic surface response, not as a generic shine slider.
5. Keep scratches and noise subtle enough not to compete with the form.
6. Preview under multiple light directions.
7. Compare the same maps in Roblox Studio.

## Common errors
Avoid overusing metalness on paint, plastic, and rubber; baking strong highlights into albedo and lighting the object again; using normal detail to disguise poor geometry; roughness noise that reads like dirt/static; and assuming Blender transparency behaves identically in Studio.

## Style consistency
Keep roughness ranges, colour response, edge wear, and texture sharpness consistent across assets in the same game world. Starter values are not universal physical constants.
