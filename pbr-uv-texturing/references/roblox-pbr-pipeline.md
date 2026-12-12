# Roblox PBR pipeline

## Authoring maps
Roblox SurfaceAppearance uses colour/albedo, tangent-space normal, roughness, metalness, and emissive mask maps. Follow current Creator Hub documentation for channel conventions and import limits. Use OpenGL tangent-space normals for the Roblox workflow described by Creator Hub.

## Colour and data
Treat albedo as surface colour, not a photograph of the object under one light. Normal, roughness, metalness, and mask maps are data and should be interpreted as Non-Color in Blender. Keep maps aligned in dimensions and UV layout.

## Material reasoning
Ceramic, plastic, painted metal, bare metal, and rubber are not interchangeable presets. Metalness describes metallic surface response, not simply whether the object contains metal underneath paint. Tune roughness against references and inspect multiple light directions.

## UV quality
Check distortion on curved areas, padding between islands, texel density consistency, mirrored overlap suitability, and seam placement. Roblox SurfaceAppearance uses one UV set per mesh component; prepare assets accordingly.

## Validation
Blender shader preview is not identical to Studio. Import the asset and inspect map assignment, colour, normal direction, roughness response, and visible seams in Roblox Studio. Check current Creator Hub texture specifications before final resolution decisions.

## Official documentation
- https://create.roblox.com/docs/art/modeling/surface-appearance
- https://create.roblox.com/docs/art/modeling/texture-specifications