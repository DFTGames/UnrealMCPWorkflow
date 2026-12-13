# SequencerAnimTools.SequencerAnimToolsEditorLibrary

Scripting for the Sequencer animation tools: motion trails, Time Posing and the Edit Pivot tool. Python: unreal.SequencerAnimToolsLibrary.
Every function raises a script error with the reason when it cannot do what was asked.
Functions that take a LevelSequence need it open and focused in the level editor's Sequencer.
Motion trail pin, space and offset functions need trails visible (SetMotionTrailsVisible); trail ids change whenever trails are
rebuilt (hidden and shown again, or a Sequencer opens or closes), so read them again with GetPinnedMotionTrails.
Frame parameters are display-rate frames unless TimeUnit is TickResolution.

Call via `call_tool` with `toolset_name="SequencerAnimTools.SequencerAnimToolsEditorLibrary"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SequencerAnimTools.SequencerAnimToolsEditorLibrary.<ToolName>", ...]`, several tools per call.

- `AreMotionTrailsVisible()`
- `ClearMotionTrailOffset(trailId: string)`
  Remove a pinned trail's offset. Raises when the trail is not pinned
- `ClearMotionTrailSpace(trailId: string)`
  Draw a pinned trail in world space again. Raises when the trail is not pinned
- `FrameTimePosingRangeOnSelectedKeys(levelSequence: ref<LevelSequence>)`
  Fit the full-weight band of the Time Posing window to the selected keys, keeping the falloff...
- `GetMotionTrailSettings()`
- `GetPinnedMotionTrails()`
- `GetTimePosingRange(levelSequence: ref<LevelSequence>, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get the Time Posing window. Raises when Time Posing is off for the sequence
- `GetTimePosingSettings()`
- `GetTimePosingWeight(levelSequence: ref<LevelSequence>, frame: FrameNumber, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get the share of a Time Posing offset applied at a frame: 1 in the full-weight band, the...
- `IsEditPivotToolActive()`
- `IsTimePosingActive(levelSequence: ref<LevelSequence>)`
- `PinActorMotionTrail(levelSequence: ref<LevelSequence>, actor: ref<Actor>)`
  Pin an actor's motion trail without changing the actor or control selection; when the actor's...
- `PinControlRigMotionTrail(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string)`
  Pin a Control Rig control's motion trail without selecting the control. Only Transform...
- `PinSelectedMotionTrails()`
  Pin every trail currently shown for the selection, as Shift-clicking Motion Paths does. Raises...
- `PinSocketMotionTrail(levelSequence: ref<LevelSequence>, component: ref<SceneComponent>, socketName: string)`
  Pin the motion trail of a socket or bone, as Motion Paths > Pin Socket does. The component or...
- `SetEditPivotToolActive(bActive: bool)`
  Turn the Edit Pivot tool on or off in the level editor, as the Animation Mode "Temporary...
- `SetMotionTrailOffset(trailId: string, offset: Vector)`
  Draw a pinned trail moved by an offset, in the space of the object at each frame, without...
- `SetMotionTrailSettings(inSettings: SequencerMotionTrailSettings)`
  Set the motion trail display settings and save them to the editor preferences (KeyColor lasts...
- `SetMotionTrailSpace(trailId: string, spaceActor: ref<Actor>, componentOrSocketName: string)`
  Draw a pinned trail relative to another actor, or to one of its components, sockets or bones...
- `SetMotionTrailsVisible(bVisible: bool)`
  Show or hide actor and Control Rig motion trails, as the Animation Mode "Motion Paths" button...
- `SetTimePosingActive(levelSequence: ref<LevelSequence>, bActive: bool)`
  Turn Time Posing on or off for a sequence. Turning it on places the window by LinkMode: around...
- `SetTimePosingRange(levelSequence: ref<LevelSequence>, inRange: SequencerTimePosingRange, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Set the Time Posing window, one undoable step; anchors snap to display frames. With LinkMode...
- `SetTimePosingSettings(inSettings: SequencerTimePosingSettings)`
  Set the Time Posing preferences and save them to the editor preferences. The struct holds...
- `TimePoseActorWorldTransform(levelSequence: ref<LevelSequence>, actor: ref<Actor>, frame: FrameNumber, worldTransform: object, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Key an actor's world transform at a frame and spread the change across the Time Posing window...
