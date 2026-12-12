# Weight painting and deformation review

## Automatic weights are only a first pass
Inspect important poses at shoulders, elbows, wrists, hips, knees, neck, tail roots, and regions where parts approach one another. A mesh can look correct in rest pose and still collapse when a joint rotates.

## Weight review sequence
1. Confirm the Armature modifier targets the correct armature.
2. Check vertex groups against intended deform bones.
3. Inspect unweighted vertices and unexpected groups.
4. Check influence counts against the target platform limit.
5. Pose one joint at a time, then test combinations.
6. Inspect silhouette and internal overlap.
7. Correct weight bleed and collapsing transitions.
8. Recheck after topology or rest-pose changes.

## Pose test set
Use neutral, moderate, and extreme test poses. Include flexion, extension, twist, and contact poses relevant to intended animation.

## Diagnose defects
- **Pinching:** abrupt weight gradients or insufficient supporting topology.
- **Volume loss:** refine weights and topology or use corrective methods supported by the pipeline.
- **Weight bleed:** vertices are influenced by unrelated bones.
- **Detached rigid detail:** parent it correctly instead of deforming it.
- **Unexpected bulge:** inspect overlapping influences and bone placement.
- **Unweighted region:** decide whether it should be rigidly attached, weighted, or intentionally unused.

## Keep rigid parts rigid
Plates, eyes, claws, hard accessories, and mechanical details often need rigid attachment or limited weights. Do not smooth every transition when the design requires a hard separation.

## Acceptance
Record target rig, bone count, influence limits, unweighted exceptions, pose tests, and remaining defects. Re-test after topology or rest-pose changes.
