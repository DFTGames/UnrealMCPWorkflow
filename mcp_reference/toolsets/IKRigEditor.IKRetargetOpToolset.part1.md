# IKRigEditor.IKRetargetOpToolset

AI tools that read and change the settings of the ops in an IK Retargeter's op stack, by the op's name (see the IK Retargeter toolset
for adding, removing and listing ops). A tool raises a script error, and changes nothing, if the retargeter is missing, cannot be read or
changed, or has no op of that type with that name.
Generated from the script API by the IK Rig toolset generator; keep in step with the controllers.

Call via `call_tool` with `toolset_name="IKRigEditor.IKRetargetOpToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["IKRigEditor.IKRetargetOpToolset.<ToolName>", ...]`, several tools per call.

- `AddCopyBasePoseOpBoneToExclude(retargeter: ref<IKRetargeter>, opName: string, inBoneName: string)`
  Add a bone to the "BonesToExclude" array
- `AddFilterBoneOpBoneToFilter(retargeter: ref<IKRetargeter>, opName: string, inTargetBone: string)`
  Add a target bone to filter
- `ClearFilterBoneOpBonesToFilter(retargeter: ref<IKRetargeter>, opName: string)`
  Clear all the bones
- `ClearPinBoneOpAllBonePairs(retargeter: ref<IKRetargeter>, opName: string)`
  Clear all the bone pairs
- `GetAdditivePoseOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetAlignPoleVectorOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetBlendToSourceOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetCopyBasePoseOpBonesToExclude(retargeter: ref<IKRetargeter>, opName: string)`
  Get an array of all the excluded bones
- `GetCopyBasePoseOpCopyFromStart(retargeter: ref<IKRetargeter>, opName: string)`
  Get the name of the bone to use as the "Copy From Start" in the op
- `GetCopyBasePoseOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetCurveRemapOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetFKChainsOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetFilterBoneOpAllBonesToFilter(retargeter: ref<IKRetargeter>, opName: string)`
  Get all the bones currently stored in the op
- `GetFilterBoneOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetFloorConstraintOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetIKChainsOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetOffsetGoalsOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetPelvisMotionOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetPelvisMotionOpSourcePelvisBone(retargeter: ref<IKRetargeter>, opName: string)`
  Get the pelvis bone for the source
- `GetPelvisMotionOpTargetPelvisBone(retargeter: ref<IKRetargeter>, opName: string)`
  Get the pelvis bone for the target
- `GetPinBoneOpAllBonePairs(retargeter: ref<IKRetargeter>, opName: string)`
  Get all the bone pairs currently stored in the op
- `GetPinBoneOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetRetargetPoseOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetRootMotionOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetRootMotionOpSourceRootBone(retargeter: ref<IKRetargeter>, opName: string)`
  Get the root bone for the source
- `GetRootMotionOpTargetPelvisBone(retargeter: ref<IKRetargeter>, opName: string)`
  Get the pelvis bone for the target
- `GetRootMotionOpTargetRootBone(retargeter: ref<IKRetargeter>, opName: string)`
  Get the root bone for the target
- `GetRunIKRigOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetScaleGoalsOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetScaleSourceOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetSpeedPlantingOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
- `GetStretchChainOpSettings(retargeter: ref<IKRetargeter>, opName: string)`
  Get the current op settings as a struct
