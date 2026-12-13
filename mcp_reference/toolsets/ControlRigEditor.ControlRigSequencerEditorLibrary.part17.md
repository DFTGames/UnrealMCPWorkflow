# ControlRigEditor.ControlRigSequencerEditorLibrary (part 17 of 18)

- `SetLocalControlRigTransforms(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frames: [FrameNumber], values: [object], timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Set ControlRig Control's Transform values at specific times
- `SetLocalControlRigVector2D(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frame: FrameNumber, value: Vector2D, timeUnit?: EMovieSceneTimeUnit = "DisplayRate", bSetKey?: bool = true)`
  Set ControlRig Control's Vector2D value at specific time
- `SetLocalControlRigVector2Ds(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frames: [FrameNumber], values: [Vector2D], timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Set ControlRig Control's Vector2D values at specific times
- `SetSelectionSetActorActive(actor: ref<Actor>, bActive: bool)`
  Mark an actor active or inactive for selection sets, as its checkbox in the panel does...
- `SetSelectionSetProperties(id: string, properties: ControlRigSelectionSetProperties)`
  Set a selection set's name, color and row. Only the fields that differ are applied, in one...
- `SetSelectionSetVisibility(id: string, visibility: EControlRigSelectionSetVisibility, bMirror?: bool = false)`
  Show, hide or isolate a selection set's controls on the actors selected in the viewport, as...
- `SetSelectionSetsUseViewportSelection(bUseViewportSelection: bool)`
  Set whether selection sets act on the actors selected in the viewport, or on the actors marked...
- `ShowAllControls(inSection: ref<MovieSceneSection>)`
  Unmask every control on the section so all of them are animated
- `ShowAllSelectionSetActorControls(actor: ref<Actor>)`
  Show every control on an actor's Control Rigs, as the actor's Show All in the Selection Sets...
- `SmartReduceSection(movieSceneSection: ref<MovieSceneSection>, reduceParams: SmartReduceParams)`
  Perform the Smart Reduce filter over a Control Rig section in the level sequence open in...
- `SnapControlRig(levelSequence: ref<LevelSequence>, startFrame: FrameNumber, endFrame: FrameNumber, childrenToSnap: ControlRigSnapperSelection, parentToSnap: ControlRigSnapperSelection, snapSettings: ref<ControlRigSnapSettings>, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Peform a Snap operation to snap the children to the parent
- `SnapControlRigAsync(levelSequence: ref<LevelSequence>, startFrame: FrameNumber, endFrame: FrameNumber, childrenToSnap: ControlRigSnapperSelection, parentToSnap: ControlRigSnapperSelection, snapSettings: ref<ControlRigSnapSettings>, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  SnapControlRig as an async operation. See SnapControlRig for the parameters
- `SpaceCompensate(inControlRig: ref<ControlRig>, inTime: FrameNumber, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Perform compensation for any spaces at the specified time for the specified control rig
