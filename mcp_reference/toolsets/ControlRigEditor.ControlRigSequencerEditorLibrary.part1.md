# ControlRigEditor.ControlRigSequencerEditorLibrary

Helper functions to animate Control Rigs in level sequences from Python, Blueprints, and AI tools.

Invalid inputs, inaccessible or read-only assets, and failed operations raise a script error (a Python exception)
instead of returning a sentinel. A boolean that answers a question or reports whether anything changed (for example IsolateLinkedAnimTrack)
is a result, not an error. Most functions need the level sequence open in Sequencer, and some need Animation Mode active.
Frame parameters are display-rate frames unless TimeUnit is TickResolution.
Transform spaces: Local is the control's value (relative to its parent and offset), Global is Control Rig (component) space,
and World is world space.
The SetLocalControlRig* setters and SetControlRigWorldTransform(s) raise, without setting or keying anything, when the rig overrides
the value on evaluation (a control driven by rig logic, for example an FK control matched to IK). The check is one rig evaluation per
call. SetLocalControlRig* check in the rig's current pose, so only when the frame (the first frame for plural setters) is the current time;
SetControlRigWorldTransform(s) evaluate the sequence at the first frame first. Layered rigs, constrained controls and interactive drags are not checked.

Call via `call_tool` with `toolset_name="ControlRigEditor.ControlRigSequencerEditorLibrary"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["ControlRigEditor.ControlRigSequencerEditorLibrary.<ToolName>", ...]`, several tools per call.

- `AddAnimLayerFromSelection()`
  Add an anim layer containing the controls and objects selected in Sequencer, adding the Base...
- `AddAutoBake(inBindings: [MovieSceneBindingProxy])`
  Set up auto-bake recorders for the linked anim sequences on the given bindings. Equivalent to...
- `AddAutoBakeWithAnimSequences(inBindings: [MovieSceneBindingProxy], inAnimSequences: [ref<AnimSequence>])`
  Same as AddAutoBake, but links pre-created anim sequences instead of prompting for new ones...
- `AddConstraint(world: ref<World>, inType: ETransformConstraintType, inChild: ref<TransformableHandle>, inParent: ref<TransformableHandle>, bMaintainOffset: bool)`
  Add a constraint. When a level sequence is open in Sequencer the constraint is keyed active at...
- `AddConstraintBetween(world: ref<World>, type: ETransformConstraintType, childObject: ref<Object>, childAttachment: string, parentObject: ref<Object>, parentAttachment: string, bMaintainOffset: bool, creationTime?: EControlRigConstraintCreationTime = "CurrentFrame")`
  Add a constraint between two objects, creating their transformable handles; the constraint...
- `AddControlRigAvailableSpace(controlRig: ref<ControlRig>, controlName: string, space: RigElementKey)`
  Add a space to the end of a control's space picker list, as the level editor's Add Space does...
- `AddMirroredControlsToSelection()`
  Add the mirrored counterparts of the selected controls to the selection. Requires Animation...
- `AddSelectedToAnimLayer(index: int)`
  Add the controls and objects selected in Sequencer to an anim layer, as the panel's Add...
- `AddSelectionToSelectionSet(id: string)`
  Add the controls and actors selected in Sequencer to a selection set. Raises a script error if...
- `AdjustmentBlendAnimLayer(index: int)`
  Adjustment blend an anim layer into the Base layer, as the Animation Layers panel's Adjustment...
- `BakeConstraint(world: ref<World>, constraint: ref<TickableConstraint>, frames: [FrameNumber], timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Bake the constraint to keys based on the passed in frames. This will use the open sequencer to...
- `BakeConstraintsWithSettings(world: ref<World>, constraints: [ref<TickableConstraint>], settings: BakingAnimationKeySettings)`
  Bake transform constraints to keys over the frame range in Settings, using the level sequence...
- `BakeConstraintsWithSettingsAsync(world: ref<World>, constraints: [ref<TickableConstraint>], settings: BakingAnimationKeySettings)`
  BakeConstraintsWithSettings as an async operation. See BakeConstraintsWithSettings for the...
- `BakeControlRigSpace(inSequence: ref<LevelSequence>, inControlRig: ref<ControlRig>, inControlNames: [string], inSettings: RigSpacePickerBakeSettings, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Bake specified Control Rig Controls to a specified Space based upon the current settings...
