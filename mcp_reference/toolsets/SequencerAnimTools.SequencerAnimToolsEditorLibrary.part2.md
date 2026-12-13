# SequencerAnimTools.SequencerAnimToolsEditorLibrary (part 2 of 2)

- `TimePoseControlRigWorldTransform(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frame: FrameNumber, worldTransform: object, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Key a Control Rig control's world transform at a frame and spread the change across the Time...
- `TransformActorsAboutPivot(levelSequence: ref<LevelSequence>, actors: [ref<Actor>], frames: [FrameNumber], delta: object, pivotTransform: object, bKeepOrientation?: bool = false, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Key actors transformed about a pivot at each frame, as the Edit Pivot tool does in Pose mode:...
- `UnpinAllMotionTrails()`
  Unpin every actor, control and socket trail
- `UnpinMotionTrail(trailId: string)`
  Unpin a motion trail; it stays drawn while its actor or control is selected. Raises when the...
- `UnpinSelectedMotionTrails()`
  Unpin the pinned trails of the selected actors and controls, as Alt-clicking Motion Paths does
