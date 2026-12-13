# ControlRigEditor.ControlRigSequencerEditorLibrary (part 7 of 18)

- `GetControlValues(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlNames: [string], frames: [FrameNumber], timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get an array per frame of specified control rig values for the specified control names. Use...
- `GetControlValuesAsync(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlNames: [string], frames: [FrameNumber], timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  GetControlValues read after the next editor world tick. See GetControlValues for the...
- `GetControlsMask(inSection: ref<MovieSceneSection>, controlName: string)`
  Whether the section animates the given control (true) or has it masked out (false)
- `GetDefaultParentKey()`
  Get the key that names a control's default parent, for use as a space in SetControlRigSpace
- `GetFKControlRigActiveControls(controlRig: ref<ControlRig>)`
  Get the controls an FK Control Rig animates, as its Select Bones To Animate dialog shows them...
- `GetFKControlRigApplyMode(inControlRig: ref<ControlRig>)`
  Get FKControlRig Apply Mode. The rig must be an FK Control Rig
- `GetLinkedAnimSequences(binding: MovieSceneBindingProxy)`
  Get the Anim Sequences linked to a binding, with each link's export settings, as Create Linked...
- `GetLinkedAnimTrack(inBinding: MovieSceneBindingProxy)`
  Get the linked animation track for the given binding (read-only lookup)
- `GetLocalControlRigBool(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frame: FrameNumber, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get ControlRig Control's bool value at a specific time
- `GetLocalControlRigBools(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frames: [FrameNumber], timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get ControlRig Control's bool values at specific times
- `GetLocalControlRigEulerTransform(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frame: FrameNumber, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get ControlRig Control's EulerTransform value at a specific time
- `GetLocalControlRigEulerTransforms(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frames: [FrameNumber], timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get ControlRig Control's EulerTransform values at specific times
- `GetLocalControlRigFloat(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frame: FrameNumber, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get ControlRig Control's float value at a specific time
- `GetLocalControlRigFloats(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frames: [FrameNumber], timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get ControlRig Control's float values at specific times
