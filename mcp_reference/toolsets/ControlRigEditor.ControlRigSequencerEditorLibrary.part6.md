# ControlRigEditor.ControlRigSequencerEditorLibrary (part 6 of 18)

- `GetConstraintsForHandle(inWorld: ref<World>, inChild: ref<TransformableHandle>)`
  Get all constraints for this object, which is described by a transformable handle
- `GetConstraintsForObject(world: ref<World>, object: ref<Object>, attachment: string)`
  Get the constraints whose child is an object, identified the same way as in...
- `GetControlRigAvailableSpaces(controlRig: ref<ControlRig>, controlName: string)`
  Get the spaces the level editor's space picker lists for a control after its default parent...
- `GetControlRigControls(controlRig: ref<ControlRig>)`
  Get the controls of a Control Rig in hierarchy order, with each control's value type
- `GetControlRigControlsVisible(controlRig: ref<ControlRig>, moduleName?: string = "")`
  Whether a Control Rig's control shapes are visible in the viewport; with ModuleName, a module...
- `GetControlRigOverrides(controlRig: ref<ControlRig>)`
  Get the control setting overrides on a Control Rig instance, from every override asset linked...
- `GetControlRigPoseAssetControls(poseAsset: ref<ControlRigPoseAsset>)`
  Get the names of the controls stored in a pose asset. Raises a script error if the pose asset...
- `GetControlRigPriorityOrder(inTrack: ref<MovieSceneTrack>)`
  Get the Control Rig track's priority order; tracks with a higher priority evaluate first
- `GetControlRigRotationOrder(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string)`
  Get a control's rotation order in its Control Rig track: its override, if any, and the order...
- `GetControlRigSectionTransformMask(inSection: ref<MovieSceneSection>)`
  Get which transform and weight channels a Control Rig section animates (its Active Channels)
- `GetControlRigSpaceKeys(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get the control's space keys in time order, each with the space as SetControlRigSpace takes...
- `GetControlRigWorldTransform(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frame: FrameNumber, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get ControlRig Control's World Transform at a specific time
- `GetControlRigWorldTransforms(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frames: [FrameNumber], timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get ControlRig Control's World Transforms at specific times. The scene is evaluated at its...
- `GetControlRigWorldTransformsAsync(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frames: [FrameNumber], timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  GetControlRigWorldTransforms read after the next editor world tick. See...
- `GetControlRigs(levelSequence: ref<LevelSequence>)`
  Get all of the control rigs and their bindings in the level sequence
