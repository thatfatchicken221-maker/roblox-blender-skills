# Texture budget and Studio validation

## Plan a texture budget
Choose resolution from object size, camera distance, importance, surface detail, and target device performance. Large images are not automatically higher quality; they can waste memory when the detail is never visible.

Roblox publishes current texture file, UV, PBR map, and resolution specifications. Re-check the live Creator Hub documentation before delivery because technical limits can change.

## Record every map
For each asset, record mesh component, UV set, map type, image filename/dimensions, colour-space interpretation, intentional UV overlaps, packaging method, and Studio import status. Use predictable names such as `Asset_Body_Color`, `Asset_Body_Normal`, and `Asset_Body_Roughness`.

## Studio validation
1. Import through the current Studio 3D Importer.
2. Confirm that intended images are available and assigned.
3. Inspect albedo under neutral lighting.
4. Check normal direction on curved surfaces and hard transitions.
5. Compare roughness and metalness with Blender.
6. Check seams and texture clarity at gameplay distance.
7. Verify the expected UV set is being used.

## Failure triage
- Missing texture: check paths, supported format, embedding/separate upload, and assignment.
- Wrong normal response: check OpenGL tangent-space orientation and data interpretation.
- Blurry result: check image size, UV density, map assignment, and camera distance.
- Unexpected shine: inspect roughness, metalness, and lighting.
- Visible seams: inspect padding, island borders, and bake dilation.

## Completion rule
Blender preview is an authoring check, not final platform validation. Record Studio test date, imported object, maps checked, visible defects, and pass/fail status.
