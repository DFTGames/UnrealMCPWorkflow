# AnimationAssistantToolset.SequencerDirectorToolset

Sequencer Director Blueprint toolset.

- GetOrCreateDirectorBlueprint(sequence) returns a UBlueprint handle that
BlueprintToolset (AddFunctionGraph, AddFunctionParam, CreateNode,
ConnectPins, CompileBlueprint, ...) and BlueprintDslToolset.Write operate
on. Use it when the Director BP work needs low-level node authoring.

- AddEventKey(...) is a one-call wrapper that creates the endpoint on the
Director BP, builds the FMovieSceneEvent, and adds the key on the event
section's channel, for the simple "fire MyFunc on Player at frame N" case.

- CreateDynamicBindingResolver(...) creates a resolver function endpoint
on the Director BP and binds it to the binding's FMovieSceneDynamicBinding.
Returns the K2Node_FunctionEntry so callers can author the function body
via BlueprintToolset.CreateNode / ConnectPins.

- CreateConditionEndpoint(...) does the same for a section or track condition.

Call via `call_tool` with `toolset_name="AnimationAssistantToolset.SequencerDirectorToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["AnimationAssistantToolset.SequencerDirectorToolset.<ToolName>", ...]`, several tools per call.

- `AddEventKey(sequence: ref<MovieSceneSequence>, eventSection: ref<MovieSceneEventSectionBase>, boundObject: ref<Object>, functionName: string, frame: int, bCallInEditor?: bool = true)`
  Author a complete event key end-to-end on an Event track section...
- `CreateConditionEndpoint(sequence: ref<MovieSceneSequence>, conditionHost: ref<Object>, functionName: string, rowIndex?: int = -1)`
  Create a Director Blueprint Condition function endpoint on the sequence's Director Blueprint...
- `CreateDynamicBindingResolver(sequence: ref<MovieSceneSequence>, binding: MovieSceneBindingProxy, functionName: string)`
  Create a dynamic-binding resolver function endpoint on the sequence's Director Blueprint and...
- `GetOrCreateDirectorBlueprint(sequence: ref<MovieSceneSequence>)`
  Return the Director Blueprint owned by the sequence, creating it if one does not yet exist...
