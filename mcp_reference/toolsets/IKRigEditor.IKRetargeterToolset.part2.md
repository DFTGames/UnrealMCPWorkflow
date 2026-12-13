# IKRigEditor.IKRetargeterToolset (part 2 of 5)

- `GetChildOpsByName(retargeter: ref<IKRetargeter>, inOpName: string)`
  Get the names of the ops that are parented to the op with the given name, in stack order...
- `GetCurrentRetargetPose(retargeter: ref<IKRetargeter>, sourceOrTarget: ERetargetSourceOrTarget)`
  Get the current retarget pose. Raises a script error if the asset's current pose name no...
- `GetCurrentRetargetPoseName(retargeter: ref<IKRetargeter>, sourceOrTarget: ERetargetSourceOrTarget)`
  Get the name of the current retarget pose
- `GetCurveBoundToPropertyOverride(retargeter: ref<IKRetargeter>, inOverrideSetName: string, inOpName: string, inPropertyPath: string)`
  Get the name of the curve bound to the given property override. Raises a script error, and...
- `GetIKRig(retargeter: ref<IKRetargeter>, sourceOrTarget: ERetargetSourceOrTarget)`
  Get either source or target IK Rig
- `GetIndexOfOpByName(retargeter: ref<IKRetargeter>, inOpName: string)`
  Get the index of an op
- `GetNumRetargetOps(retargeter: ref<IKRetargeter>)`
  Get the number of Ops in the stack
- `GetOpName(retargeter: ref<IKRetargeter>, inOpIndex: int)`
  Get the name of the op at the given index in the stack
- `GetOpTypeByName(retargeter: ref<IKRetargeter>, inOpName: string)`
  Get the type of the op with the given name, as the full path of its UStruct type (the form...
- `GetOpsWithChainMaps(retargeter: ref<IKRetargeter>)`
  Get the names of the ops that have a chain map (a mapping from target chains to source...
- `GetOpsWithOverrides(retargeter: ref<IKRetargeter>, inOverrideSetName: string)`
  Get the names of the ops that have property overrides in the given override set. Raises a...
- `GetOverridablePropertyPaths(retargeter: ref<IKRetargeter>, inOpName: string)`
  Get the paths of the properties of the given op that can be overridden, in the form...
- `GetOverrideSetActiveByDefault(retargeter: ref<IKRetargeter>, inOverrideSetName: string)`
  Get if the given override set is configured to be active by default. Raises a script error...
- `GetOverrideSetNames(retargeter: ref<IKRetargeter>)`
  Get the names of all the override sets in the retargeter. Use GetParentOverrideSet() to read...
- `GetParentOpByName(retargeter: ref<IKRetargeter>, inOpName: string)`
  Get the name of the parent op for the given op
- `GetParentOverrideSet(retargeter: ref<IKRetargeter>, inOverrideSetName: string)`
  Get the name of the parent for the given override set
- `GetPreviewMesh(retargeter: ref<IKRetargeter>, sourceOrTarget: ERetargetSourceOrTarget)`
  Get the preview skeletal mesh
- `GetPropertyOverridePaths(retargeter: ref<IKRetargeter>, inOverrideSetName: string, inOpName: string)`
  Get the paths of the properties of the given op that are overridden in the given override set...
- `GetPropertyOverrideValue(retargeter: ref<IKRetargeter>, inOverrideSetName: string, inOpName: string, inPropertyPath: string)`
  Get the value of a property override as text, in the form the property's type is written in...
- `GetRetargetOpEnabled(retargeter: ref<IKRetargeter>, inRetargetOpIndex: int)`
  Get enabled status of the given Op
- `GetRetargetOpTypes(retargeter: ref<IKRetargeter>)`
  Get the types of op that can be added to the stack (the ones the editor's add op menu offers)...
- `GetRetargetPoseBoneRotationOffsets(retargeter: ref<IKRetargeter>, poseName: string, sourceOrTarget: ERetargetSourceOrTarget)`
  Get all the bone rotation offsets stored in a retarget pose. This reads any pose by name, not...
- `GetRetargetPoseRootOffset(retargeter: ref<IKRetargeter>, poseName: string, sourceOrTarget: ERetargetSourceOrTarget)`
  Get the translation offset on the retarget pelvis bone stored in a retarget pose. This reads...
