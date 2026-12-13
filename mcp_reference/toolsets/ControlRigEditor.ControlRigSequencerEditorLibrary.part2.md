# ControlRigEditor.ControlRigSequencerEditorLibrary (part 2 of 18)

- `BakeControlRigSpaceAsync(inSequence: ref<LevelSequence>, inControlRig: ref<ControlRig>, inControlNames: [string], inSettings: RigSpacePickerBakeSettings, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  BakeControlRigSpace as an async operation. See BakeControlRigSpace for the parameters
- `BakeInvertedPose(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>)`
  Bake the inversion of a layered Control Rig's input pose into its keys over the playback...
- `BakeInvertedPoseAsync(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>)`
  BakeInvertedPose as an async operation. See BakeInvertedPose for the parameters
- `BakeKeys(bakeInterval: FrameNumber, movieSceneSection: ref<MovieSceneSection>)`
  Bake (resample) all keys on the specified control rig section at a fixed display-frame...
- `BakePoseAsset(binding: MovieSceneBindingProxy, frame: FrameNumber, packagePath?: string = "", assetName?: string = "", timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Bake a skeletal mesh binding's pose at a frame into a new Pose Asset, as the binding's Bake...
- `BakeTimeWarp(inSection: ref<MovieSceneControlRigParameterSection>)`
  Bake a section's time warp into its keys and remove the time warp
- `BakeToControlRigFromReference(world: ref<World>, levelSequence: ref<LevelSequence>, inRef: ControlRigAssetStrongReference, exportOptions: ref<AnimSeqExportOption>, bReduceKeys: bool, tolerance: float, binding: MovieSceneBindingProxy, bResetControls?: bool = true)`
  Bake the current animation in the binding to a Control Rig track, replacing any existing...
- `BakeToControlRigFromReferenceAsync(world: ref<World>, levelSequence: ref<LevelSequence>, inRef: ControlRigAssetStrongReference, exportOptions: ref<AnimSeqExportOption>, bReduceKeys: bool, tolerance: float, binding: MovieSceneBindingProxy, bResetControls?: bool = true)`
  BakeToControlRigFromReference as an async operation. See BakeToControlRigFromReference for the...
- `BatchGetControlTransforms(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlNames: [string], frames: [FrameNumber], space: EControlRigTransformSpace, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get an array per frame of specified control rig transforms for the specified control names
- `BatchGetControlTransformsAsync(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlNames: [string], frames: [FrameNumber], space: EControlRigTransformSpace, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  BatchGetControlTransforms read after the next editor world tick. See BatchGetControlTransforms...
- `BatchSetControlTransforms(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controls: [ArrayOfRigControlTransforms], frames: [FrameNumber], space: EControlRigTransformSpace, optionalSectionToSet?: ref<MovieSceneControlRigParameterSection> = null, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Set from Control transforms for different controls in the specified space at different frames
