# LevelSequenceEditor.LevelSequenceEditorSubsystem

ULevelSequenceEditorSubsystem
Subsystem for level sequence editor related utilities to scripts

Call via `call_tool` with `toolset_name="LevelSequenceEditor.LevelSequenceEditorSubsystem"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["LevelSequenceEditor.LevelSequenceEditorSubsystem.<ToolName>", ...]`, several tools per call.

- `AddActors(actors: [ref<Actor>])`
  Add existing actors to Sequencer. Tracks will be automatically added based on default track...
- `AddActorsByName(actorNames: [string])`
  Add all actors in the Sequencer playback world whose labels match the supplied names. Raises...
- `AddActorsToBinding(actors: [ref<Actor>], objectBinding: MovieSceneBindingProxy)`
  Assigns the given actors to the binding
- `AddNodesToNodeGroup(group: ref<MovieSceneNodeGroup>, nodes: [LevelSequenceOutlinerNodeHandle])`
  Add folders, object bindings, tracks or track rows to a Sequencer Group of the focused...
- `AddSpawnableFromClass(sequence: ref<MovieSceneSequence>, classToSpawn: ref<Object>)`
  Add a new binding to this sequence that will spawn the specified class
- `AddSpawnableFromInstance(sequence: ref<MovieSceneSequence>, objectToSpawn: ref<Object>)`
  Add a new binding to this sequence that will spawn the specified object
- `ApplyBufferedCurves()`
  Apply the buffered curves onto the selected curves of the active Sequencer's open Curve Editor
- `ApplyCurveEditorFilter(filterClass: ref<CurveEditorFilterBase>, filterSettings: object)`
  Apply a Curve Editor filter (e.g. /Script/CurveEditor.CurveEditorEulerFilter) to the selected...
- `BakeTransformWithSettings(objectBindings: [MovieSceneBindingProxy], inSettings: BakingAnimationKeySettings, params?: MovieSceneScriptingParams = {"timeUnit": "DisplayRate"})`
  Bake transform
- `BufferCurves()`
  Buffer a copy of the curves selected in the active Sequencer's open Curve Editor tree or by...
- `ChangeActorTemplateClass(objectBinding: MovieSceneBindingProxy, actorClass: ref<Actor>)`
  Sets the actor class for the spawnable or replaceable template, in the case those binding...
- `CloseCinematicViewport()`
  Switch every Cinematic Viewport back to the type its slot had before OpenCinematicViewport...
- `CloseCurveEditor()`
  Close the Curve Editor for the active Sequencer. Requires an active Sequencer
- `CloseLevelSequenceAsync()`
  Close the current sequence and wait for the editor world to tick
- `CollapseAllCurveEditorNodes()`
  Collapse every item in the active Sequencer's open Curve Editor tree
- `ConvertToCustomBinding(objectBinding: MovieSceneBindingProxy, bindingType: ref<MovieSceneCustomBinding>)`
  Convert to a custom binding of the given binding type. Raises an error when the binding cannot...
- `ConvertToPossessable(objectBinding: MovieSceneBindingProxy)`
  Convert to possessable. If there are multiple objects assigned to the spawnable
- `ConvertToSpawnable(objectBinding: MovieSceneBindingProxy)`
  Convert to spawnable. If there are multiple objects assigned to the possessable, multiple...
- `CopyBindingsToText(bindings: [MovieSceneBindingProxy])`
  Copy bindings of the focused sequence to the clipboard and return the text accepted by...
- `CopyFoldersToText(folders: [ref<MovieSceneFolder>])`
  Copy folders of the focused sequence to the clipboard and return all three text payloads...
- `CopySectionsToText(sections: [ref<MovieSceneSection>])`
  Copy sections to the clipboard and return the text accepted by PasteSectionsFromText
- `CopyTracksToText(tracks: [ref<MovieSceneTrack>])`
  Copy tracks to the clipboard and return the text accepted by PasteTracksFromText
- `CreateCameraBinding(bSpawnable: bool)`
  Create a cine camera in the active Sequencer and return its binding. A spawnable camera is...
- `CreateNodeGroup(name: string, nodes: [LevelSequenceOutlinerNodeHandle])`
  Create a Sequencer Group in the focused sequence holding Nodes, which may be empty. Nodes must...
- `DeleteNodeGroup(group: ref<MovieSceneNodeGroup>)`
  Delete a Sequencer Group of the focused sequence
- `DiscardPreAnimatedState(bindings: [MovieSceneBindingProxy])`
  Discard the pre-animated state the open Sequencer holds for the objects these bindings resolve...
- `EmptyCurveEditorSelection()`
  Clear the active Curve Editor's selected keys
- `ExpandAllCurveEditorNodes()`
  Expand every item in the active Sequencer's open Curve Editor tree
- `ExpandAllOutlinerNodes(bExpanded?: bool = true)`
  Expand or collapse every row that has a path, including rows whose path is ambiguous...
