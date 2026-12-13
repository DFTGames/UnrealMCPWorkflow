# IKRigEditor.IKRigToolset (part 3 of 3)

- `SetBoneExcluded(iKRig: ref<IKRigDefinition>, boneName: string, bExclude: bool)`
  Include/exclude a bone from all the solvers. All bones are included by default
- `SetEndBone(iKRig: ref<IKRigDefinition>, endBoneName: string, solverIndex: int)`
  Set the end bone on a given solver. (not all solvers require extra end bones, checks...
- `SetGoalBone(iKRig: ref<IKRigDefinition>, goalName: string, newBoneName: string)`
  The the Bone that the given Goal should be parented to / associated with
- `SetGoalCurrentTransform(iKRig: ref<IKRigDefinition>, goalName: string, transform: object)`
  Set the Goal to the given global-space transform. Raises a script error, and changes nothing...
- `SetRetargetChainEndBone(iKRig: ref<IKRigDefinition>, chainName: string, endBoneName: string)`
  Set the End Bone for the given Chain. Returns true if operation was successful
- `SetRetargetChainGoal(iKRig: ref<IKRigDefinition>, chainName: string, goalName: string)`
  Set the Goal for the given Chain. Returns true if operation was successful
- `SetRetargetChainStartBone(iKRig: ref<IKRigDefinition>, chainName: string, startBoneName: string)`
  Set the Start Bone for the given Chain. Returns true if operation was successful
- `SetRetargetRoot(iKRig: ref<IKRigDefinition>, rootBoneName: string)`
  Set the Pelvis Bone of the retargeting (can only be one). Raises a script error, and leaves...
- `SetRootMotionBone(iKRig: ref<IKRigDefinition>, rootBoneName: string)`
  Set the bone used to store root motion for the skeleton (could be different from the root of...
- `SetSkeletalMesh(iKRig: ref<IKRigDefinition>, skeletalMesh: ref<SkeletalMesh>)`
  Sets the preview mesh to use. Loads the hierarchy into the asset's IKRigSkeleton. Returns true...
- `SetSolverEnabled(iKRig: ref<IKRigDefinition>, solverIndex: int, bIsEnabled: bool)`
  Set enabled/disabled status of the given solver
- `SetStartBone(iKRig: ref<IKRigDefinition>, rootBoneName: string, solverIndex: int)`
  Set the root bone on a given solver. (not all solvers support root bones, checks...
- `SortRetargetChains(iKRig: ref<IKRigDefinition>)`
  Sort the Chains from root to tip, based on the Start Bone of each Chain. This does not change...
- `ValidateIKRig(iKRig: ref<IKRigDefinition>, skeletalMesh?: ref<SkeletalMesh> = null)`
  Check whether the IK Rig can run on a skeletal mesh, and if not why, by setting it up the way...
