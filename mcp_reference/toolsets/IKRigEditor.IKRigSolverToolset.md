# IKRigEditor.IKRigSolverToolset

AI tools that read and change the settings of an IK Rig's solvers, by the solver's index in the solver stack (see the IK Rig toolset
for adding, removing and listing solvers). A tool raises a script error, and changes nothing, if the IK Rig is missing, cannot be read
or changed, or has no solver of that type at that index.
Generated from the script API by the IK Rig toolset generator; keep in step with the controllers.

Call via `call_tool` with `toolset_name="IKRigEditor.IKRigSolverToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["IKRigEditor.IKRigSolverToolset.<ToolName>", ...]`, several tools per call.

- `GetBodyMoverGoalSettings(iKRig: ref<IKRigDefinition>, solverIndex: int, inGoalName: string)`
  Get the settings for the specified goal
- `GetBodyMoverSolverSettings(iKRig: ref<IKRigDefinition>, solverIndex: int)`
  Get the current solver settings as a struct
- `GetFullBodyIKBoneSettings(iKRig: ref<IKRigDefinition>, solverIndex: int, inBoneName: string)`
  Get the settings associated with a particular bone. Note that you must AddBoneSettings() using...
- `GetFullBodyIKGoalSettings(iKRig: ref<IKRigDefinition>, solverIndex: int, inGoalName: string)`
  Get the settings for the specified goal
- `GetFullBodyIKSolverSettings(iKRig: ref<IKRigDefinition>, solverIndex: int)`
  Get the current solver settings as a struct
- `GetLimbSolverSettings(iKRig: ref<IKRigDefinition>, solverIndex: int)`
  Get the current solver settings as a struct
- `GetPoleSolverSettings(iKRig: ref<IKRigDefinition>, solverIndex: int)`
  Get the current solver settings as a struct
- `GetSetTransformSolverSettings(iKRig: ref<IKRigDefinition>, solverIndex: int)`
  Get the current solver settings as a struct
- `GetStretchLimbBoneSettings(iKRig: ref<IKRigDefinition>, solverIndex: int, inBoneName: string)`
  Get the settings associated with a particular bone. Note that you must AddBoneSetting() using...
- `GetStretchLimbSolverSettings(iKRig: ref<IKRigDefinition>, solverIndex: int)`
  Get the current solver settings as a struct
- `SetBodyMoverGoalSettings(iKRig: ref<IKRigDefinition>, solverIndex: int, inGoalName: string, inSettings: IKRigBodyMoverGoalSettings)`
  Set the settings for the specified goal. Raises a script error, and changes nothing, if the...
- `SetBodyMoverSolverSettings(iKRig: ref<IKRigDefinition>, solverIndex: int, inSettings: IKRigBodyMoverSettings)`
  Set the solver settings. Input is a custom struct type for this solver
- `SetFullBodyIKBoneSettings(iKRig: ref<IKRigDefinition>, solverIndex: int, inBoneName: string, inSettings: IKRigFBIKBoneSettings)`
  Apply settings to a given bone. Raises a script error, and changes nothing, if the bone has no...
- `SetFullBodyIKGoalSettings(iKRig: ref<IKRigDefinition>, solverIndex: int, inGoalName: string, inSettings: IKRigFBIKGoalSettings)`
  Set the settings for the specified goal. Raises a script error, and changes nothing, if the...
- `SetFullBodyIKSolverSettings(iKRig: ref<IKRigDefinition>, solverIndex: int, inSettings: IKRigFBIKSettings)`
  Set the solver settings. Input is a custom struct type for this solver
- `SetLimbSolverSettings(iKRig: ref<IKRigDefinition>, solverIndex: int, inSettings: IKRigLimbSolverSettings)`
  Set the solver settings. Input is a custom struct type for this solver
- `SetPoleSolverSettings(iKRig: ref<IKRigDefinition>, solverIndex: int, inSettings: IKRigPoleSolverSettings)`
  Set the solver settings. Input is a custom struct type for this solver
- `SetSetTransformSolverSettings(iKRig: ref<IKRigDefinition>, solverIndex: int, inSettings: IKRigSetTransformSettings)`
  Set the solver settings. Input is a custom struct type for this solver
- `SetStretchLimbBoneSettings(iKRig: ref<IKRigDefinition>, solverIndex: int, inBoneName: string, inSettings: IKRigStretchLimbBoneSettings)`
  Apply settings to a given bone. Raises a script error, and changes nothing, if the bone has no...
- `SetStretchLimbSolverSettings(iKRig: ref<IKRigDefinition>, solverIndex: int, inSettings: IKRigStretchLimbSettings)`
  Set the solver settings. Input is a custom struct type for this solver. The start bone, end...
