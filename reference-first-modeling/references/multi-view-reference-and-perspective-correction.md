# Multi-view reference and perspective correction

## Purpose
Extract reliable shape evidence from photographs, drawings, screenshots, or existing models without pretending that one perspective image reveals hidden dimensions.

## Build a reference set
1. Identify the exact object, version, variant, and intended state.
2. Separate **shape references** from **style references**. Shape references establish geometry; style references establish colour, material, wear, and presentation.
3. Prefer front, side, rear, top, and three-quarter views of the same variant.
4. Check that images show the same product revision and configuration. Do not combine incompatible variants as though they depict one object.
5. Keep original files. Annotate working copies without erasing source evidence.

## Read the camera before reading the shape
- Perspective makes nearer parts appear larger. Do not copy apparent ratios from a strongly angled view as if they were orthographic measurements.
- Parallel edges that converge indicate perspective. Use verticals, repeated circles, and rectangular faces to judge camera angle.
- Wide-angle views exaggerate near/far differences; long-lens photographs can compress depth.
- A Roblox screenshot can include camera FOV, character perspective, UI scale, and post-processing.
- For drawings, identify orthographic, isometric, or illustrative intent. An illustration is design evidence, not automatically a dimensional blueprint.

## Evidence confidence
Label every design fact:
- **Observed:** directly visible and repeatable across usable views.
- **Inferred:** reasonable interpretation supported by geometry or another view.
- **Unknown:** not visible or not safely inferable.

Never silently convert an inference into a fact. When views disagree, note the conflict and request a clearer view or document the approximation.

## Projection and matching workflow
1. Place references in a dedicated collection or image-editor workspace.
2. Match the viewport direction before comparing silhouettes.
3. Use orthographic alignment only for a genuinely orthographic source or a corrected image.
4. Compare stable landmarks: centreline, bounds, openings, hinge/wheel centres, panel corners, and repeated spacing.
5. Check at least two independent views before changing depth or hidden construction.
6. Keep neutral lighting and repeatable camera framing during proportion work.

## Common traps
Do not use a mood image to invent missing mechanics; treat shadows and reflections as geometry; mirror an asymmetric object for convenience; or add screws, labels, vents, and seams merely because a surface looks empty.

## Deliverable
Save a reference board with source, view, variant, confidence notes, landmarks, and unresolved geometry. Link it from the model handoff.
