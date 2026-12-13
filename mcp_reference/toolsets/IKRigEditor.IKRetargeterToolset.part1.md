# IKRigEditor.IKRetargeterToolset

AI tools that edit and inspect IK Retargeter assets: IK Rigs and preview meshes, the op stack, chain mapping, retarget poses, override sets
and variables. Each tool takes the retargeter and does what the IK Retargeter controller function of the same name does (see
UIKRetargeterController). A tool raises a script error, and changes nothing, if the retargeter is missing, cannot be read, or (for an
edit) cannot be changed.
Generated from the script API by the IK Rig toolset generator; keep in step with the controllers.

Call via `call_tool` with `toolset_name="IKRigEditor.IKRetargeterToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["IKRigEditor.IKRetargeterToolset.<ToolName>", ...]`, several tools per call.

- `AddDefaultOps(retargeter: ref<IKRetargeter>)`
  Automatically add basic retargeting operations Adds these ops in the following order: Pelvis...
- `AddNewRetargetOverrideSet(retargeter: ref<IKRetargeter>, inOverrideSetName: string)`
  Add a new override set to store retarget op setting overrides
- `AddNewVariable(retargeter: ref<IKRetargeter>, inVariableName: string)`
  Adds a new variable to the retargeter's variable container (defaults to float type)
- `AddPropertyOverrideToOp(retargeter: ref<IKRetargeter>, inOverrideSetName: string, inOpName: string, inPropertyPath: string)`
  Add a property override for a specific op within a specific override set. The override takes...
- `AddRetargetOp(retargeter: ref<IKRetargeter>, inIKRetargetOpType: string)`
  Add a new retarget op of the given type to the bottom of the stack. Returns the stack index...
- `AssignIKRigToAllOps(retargeter: ref<IKRetargeter>, inSourceOrTarget: ERetargetSourceOrTarget, inIKRig: ref<IKRigDefinition>)`
  Force all ops to use the assigned IK Rig and update their chain mappings. NOTE: some ops may...
- `AutoAlignAllBones(retargeter: ref<IKRetargeter>, sourceOrTarget: ERetargetSourceOrTarget, method?: ERetargetAutoAlignMethod = "ChainToChain")`
  Automatically align all bones in mapped chains and store in the current retarget pose. Raises...
- `AutoAlignBones(retargeter: ref<IKRetargeter>, bonesToAlign: [string], method: ERetargetAutoAlignMethod, sourceOrTarget: ERetargetSourceOrTarget)`
  Automatically align an array of bones and store in the current retarget pose
- `AutoMapChains(retargeter: ref<IKRetargeter>, autoMapType: EAutoMapChainType, bForceRemap: bool, inOpName?: string = "None")`
  Use string comparision to find "best" Source chain to map to each Target chain or clear the...
- `BindPropertyOverrideToCurve(retargeter: ref<IKRetargeter>, inCurveName: string, inOverrideSetName: string, inOpName: string, inPropertyPath: string)`
  Bind a property override to a curve, so that while the retargeter runs the curve's value...
- `BindPropertyOverrideToVariable(retargeter: ref<IKRetargeter>, inVariableName: string, inOverrideSetName: string, inOpName: string, inPropertyPath: string)`
  Bind the given variable to the given property override. This removes a curve binding. Raises a...
- `ClearPropertyOverrideBinding(retargeter: ref<IKRetargeter>, inOverrideSetName: string, inOpName: string, inPropertyPath: string)`
  Clear all bindings on the given property override. Raises a script error, and returns false...
- `CreateRetargetPose(retargeter: ref<IKRetargeter>, newPoseName: string, sourceOrTarget: ERetargetSourceOrTarget)`
  Add new retarget pose
- `DeleteVariable(retargeter: ref<IKRetargeter>, inVariableName: string)`
  Deletes a variable from the retargeter and clears any associated property bindings. Raises a...
- `DuplicateRetargetOverrideSet(retargeter: ref<IKRetargeter>, inOverrideSetName: string)`
  Duplicate an existing override set, creating a new set with all the same property overrides
- `DuplicateRetargetPose(retargeter: ref<IKRetargeter>, poseToDuplicate: string, newName: string, sourceOrTarget: ERetargetSourceOrTarget)`
  Duplicate a retarget pose
- `ExportRetargetPoseToPoseAsset(retargeter: ref<IKRetargeter>, retargetPoseName: string, sourceOrTarget: ERetargetSourceOrTarget, assetPath: string)`
  Create a Pose Asset holding a retarget pose, like the retarget editor's Export Retarget Pose...
- `GetAllTargetIKRigs(retargeter: ref<IKRetargeter>)`
  Get all target IK Rigs referenced by all ops
- `GetChainMap(retargeter: ref<IKRetargeter>, inOpName?: string = "None")`
  Get the chain map of the given op: each target chain mapped to the source chain it copies...
