# ControlRigEditor.ControlRigSequencerEditorLibrary (part 15 of 18)

- `SetControlRigWorldTransforms(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frames: [FrameNumber], worldTransforms: [object], timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Set ControlRig Control's World Transforms at a specific times
- `SetControlsMask(inSection: ref<MovieSceneSection>, controlNames: [string], bVisible: bool)`
  Set whether the section animates the given controls (bVisible true) or masks them out (false)
- `SetFKControlRigControlsActive(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlNames: [string], bActive: bool)`
  Set whether an FK Control Rig animates controls, as its Select Bones To Animate dialog does:...
- `SetLinkedAnimSequenceSettings(binding: MovieSceneBindingProxy, animSequence: ref<AnimSequence>, settings: LevelSequenceAnimSequenceLinkItem)`
  Set a linked Anim Sequence's export settings, as Edit in Sequencer's Modify Level Sequence...
- `SetLocalControlRigBool(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frame: FrameNumber, value: bool, timeUnit?: EMovieSceneTimeUnit = "DisplayRate", bSetKey?: bool = true)`
  Set ControlRig Control's bool value at specific time
- `SetLocalControlRigBools(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frames: [FrameNumber], values: [bool], timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Set ControlRig Control's bool values at specific times
- `SetLocalControlRigEulerTransform(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frame: FrameNumber, value: EulerTransform, timeUnit?: EMovieSceneTimeUnit = "DisplayRate", bSetKey?: bool = true)`
  Set ControlRig Control's EulerTransform value at specific time
- `SetLocalControlRigEulerTransforms(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frames: [FrameNumber], values: [EulerTransform], timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Set ControlRig Control's EulerTransform values at specific times
- `SetLocalControlRigFloat(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frame: FrameNumber, value: float, timeUnit?: EMovieSceneTimeUnit = "DisplayRate", bSetKey?: bool = true)`
  Set ControlRig Control's float value at specific time
- `SetLocalControlRigFloats(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frames: [FrameNumber], values: [float], timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Set ControlRig Control's float values at specific times
- `SetLocalControlRigInt(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frame: FrameNumber, value: int, timeUnit?: EMovieSceneTimeUnit = "DisplayRate", bSetKey?: bool = true)`
  Set ControlRig Control's int value at specific time
