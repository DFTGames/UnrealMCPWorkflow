# IKRigEditor.IKRigToolset (part 2 of 3)

- `GetRetargetChainGoal(iKRig: ref<IKRigDefinition>, chainName: string)`
  Get the Goal name for the given Chain
- `GetRetargetChainStartBone(iKRig: ref<IKRigDefinition>, chainName: string)`
  Get the Start Bone name for the given Chain
- `GetRetargetChains(iKRig: ref<IKRigDefinition>)`
  Get read-only access to the list of Chains. In Python (and Blueprint) this returns a copy:...
- `GetRetargetDefinition(iKRig: ref<IKRigDefinition>)`
  Get a copy of the whole retarget definition: the root motion bone, the pelvis and every chain
- `GetRetargetRoot(iKRig: ref<IKRigDefinition>)`
  Get the name of the Pelvis Bone of the retargeting (can only be one)
- `GetRootMotionBone(iKRig: ref<IKRigDefinition>)`
  Get the bone used to store root motion for the skeleton (could be different from the root of...
- `GetSkeletalMesh(iKRig: ref<IKRigDefinition>)`
  Get the skeletal mesh this asset is initialized with
- `GetSolverEnabled(iKRig: ref<IKRigDefinition>, solverIndex: int)`
  Get enabled status of the given solver
- `GetSolverName(iKRig: ref<IKRigDefinition>, solverIndex: int)`
  Get the display name of the solver at the given stack index, for example "Full Body IK"...
- `GetSolverType(iKRig: ref<IKRigDefinition>, solverIndex: int)`
  Get the type of the solver at the given stack index, as the full package path of its UStruct...
- `GetSolverTypes(iKRig: ref<IKRigDefinition>)`
  Get the types of solver that can be added to the stack, as the full package path of each...
- `GetStartBone(iKRig: ref<IKRigDefinition>, solverIndex: int)`
  Get the name of the root bone on a given solver. (not all solvers support start bones, checks...
- `IsGoalConnectedToAnySolver(iKRig: ref<IKRigDefinition>, goalName: string)`
  Returns true if the given Goal is connected to ANY solver. False otherwise
- `IsGoalConnectedToSolver(iKRig: ref<IKRigDefinition>, goalName: string, solverIndex: int)`
  Returns true if the given Goal is connected to the given Solver. False otherwise
- `IsSkeletalMeshCompatible(iKRig: ref<IKRigDefinition>, skeletalMeshToCheck: ref<SkeletalMesh>)`
  Returns true if the provided skeletal mesh could be used with this IK Rig. Raises a script...
- `MirrorRetargetChain(iKRig: ref<IKRigDefinition>, chainName: string)`
  Add a copy of the given Chain on the opposite side of the skeleton (the chain the editor's...
- `MoveRetargetChain(iKRig: ref<IKRigDefinition>, chainName: string, newIndex: int)`
  Move the given Chain to the given position in the list of Chains (0 is the first). This does...
- `MoveSolverInStack(iKRig: ref<IKRigDefinition>, solverToMoveIndex: int, targetSolverIndex: int)`
  Move the solver at the given index to the target index
- `RemoveBoneSetting(iKRig: ref<IKRigDefinition>, boneName: string, solverIndex: int)`
  Remove settings for the given Bone/Solver. Raises a script error, and changes nothing, if...
- `RemoveGoal(iKRig: ref<IKRigDefinition>, goalName: string)`
  Remove the Goal by name
- `RemoveRetargetChain(iKRig: ref<IKRigDefinition>, chainName: string)`
  Remove a Chain with the given name. Returns true if a Chain was removed
- `RemoveSolver(iKRig: ref<IKRigDefinition>, solverIndex: int)`
  Remove the solver at the given stack index
- `RenameGoal(iKRig: ref<IKRigDefinition>, oldName: string, potentialNewName: string)`
  Rename a Goal. Returns new name, which may be different after being sanitized. Raises a script...
- `RenameRetargetChain(iKRig: ref<IKRigDefinition>, chainName: string, newChainName: string)`
  Renamed the given Chain. Returns the new name. Raises a script error, returns ChainName and...
- `ResetGoalTransforms(iKRig: ref<IKRigDefinition>)`
  Reset all Goals back to the transforms of the bones they are attached to (the same as Reset...
