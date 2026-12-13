# IKRigEditor.IKRetargeterToolset (part 4 of 5)

- `RemoveRetargetPose(retargeter: ref<IKRetargeter>, poseToRemove: string, sourceOrTarget: ERetargetSourceOrTarget)`
  Remove a retarget pose
- `RenameRetargetOverrideSet(retargeter: ref<IKRetargeter>, inOverrideSetName: string, inNewName: string)`
  Rename an existing override set
- `RenameRetargetPose(retargeter: ref<IKRetargeter>, oldPoseName: string, newPoseName: string, sourceOrTarget: ERetargetSourceOrTarget)`
  Rename current retarget pose
- `RenameVariable(retargeter: ref<IKRetargeter>, inVariableName: string, inNewName: string)`
  Renames an existing variable and updates all internal property bindings to reflect the new...
- `ResetChainSettingsInAllOps(retargeter: ref<IKRetargeter>, inTargetChainName: string)`
  Tell each op to reset any settings associated with this chain
- `ResetChainSettingsToDefault(retargeter: ref<IKRetargeter>, inTargetChainName: string, inOpName: string)`
  Reset the settings for the given chain in the given op back to the defaults
- `ResetRetargetPose(retargeter: ref<IKRetargeter>, poseToReset: string, bonesToReset: [string], sourceOrTarget: ERetargetSourceOrTarget)`
  Reset a retarget pose for the specified bones
- `RunOpInitialSetup(retargeter: ref<IKRetargeter>, inOpIndex: int)`
  Force the op to run the initial setup. This is normally run when an Op is added through the...
- `SetCurrentRetargetPose(retargeter: ref<IKRetargeter>, currentPose: string, sourceOrTarget: ERetargetSourceOrTarget)`
  Change which retarget pose is used by the retargeter at runtime
- `SetIKRig(retargeter: ref<IKRetargeter>, sourceOrTarget: ERetargetSourceOrTarget, iKRig: ref<IKRigDefinition>)`
  Set the IK Rig to use as the source or target (to copy animation FROM/TO) The ops that use...
- `SetOpName(retargeter: ref<IKRetargeter>, inName: string, inOpIndex: int)`
  Set the name of the op at the given index in the stack
- `SetOverrideSetActiveByDefault(retargeter: ref<IKRetargeter>, inOverrideSetName: string, bActiveByDefault: bool)`
  Set the given override set to be active by default (unless otherwise overridden by the user)...
- `SetParentOpByName(retargeter: ref<IKRetargeter>, inChildOpName: string, inParentOpName: string)`
  Set the name of the op to parent this op to Children ops are forced to execute before their...
- `SetParentOverrideSet(retargeter: ref<IKRetargeter>, inOverrideSetName: string, inParentName: string)`
  Assign a parent to the given override set. NOTE: Override sets can be applied hierarchically...
- `SetPreviewMesh(retargeter: ref<IKRetargeter>, sourceOrTarget: ERetargetSourceOrTarget, inPreviewMesh: ref<SkeletalMesh>)`
  Set the preview skeletal mesh for either source or target Raises a script error, and changes...
- `SetPropertyOverrideValue(retargeter: ref<IKRetargeter>, inOverrideSetName: string, inOpName: string, inPropertyPath: string, inValue: string)`
  Set the value of a property override from text, in the form GetPropertyOverrideValue()...
- `SetRetargetOpEnabled(retargeter: ref<IKRetargeter>, inRetargetOpIndex: int, bIsEnabled: bool)`
  Toggle an op on/off
- `SetRetargetPoseBoneRotationOffset(retargeter: ref<IKRetargeter>, poseName: string, boneName: string, rotationOffset: Quat, sourceOrTarget: ERetargetSourceOrTarget)`
  Set the rotation offset of a bone in a retarget pose. This changes any pose by name, not only...
- `SetRetargetPoseRootOffset(retargeter: ref<IKRetargeter>, poseName: string, translationOffset: Vector, sourceOrTarget: ERetargetSourceOrTarget)`
  Set the translation offset on the retarget pelvis bone in a retarget pose. This changes any...
- `SetRootOffsetInRetargetPose(retargeter: ref<IKRetargeter>, translationOffset: Vector, sourceOrTarget: ERetargetSourceOrTarget)`
  Set the translation offset on the retarget pelvis bone for the current retarget pose
