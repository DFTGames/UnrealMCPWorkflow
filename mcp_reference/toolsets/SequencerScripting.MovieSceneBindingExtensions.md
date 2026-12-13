# SequencerScripting.MovieSceneBindingExtensions

Function library containing methods that should be hoisted onto FMovieSceneBindingProxies for scripting

Call via `call_tool` with `toolset_name="SequencerScripting.MovieSceneBindingExtensions"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SequencerScripting.MovieSceneBindingExtensions.<ToolName>", ...]`, several tools per call.

- `AddTrack(inBinding: MovieSceneBindingProxy, trackType: ref<MovieSceneTrack>)`
  Add a new track to the specified binding
- `FindTracksByType(inBinding: MovieSceneBindingProxy, trackType: ref<MovieSceneTrack>)`
  Find all tracks within a given binding of the specified type
- `GetChildPossessables(inBinding: MovieSceneBindingProxy)`
  Get all the children of this binding. Actor bindings can own child possessable bindings for...
- `GetDisplayName(inBinding: MovieSceneBindingProxy)`
  Get this binding's name
- `GetTracks(inBinding: MovieSceneBindingProxy)`
  Get all the tracks stored within this binding
- `IsValid(inBinding: MovieSceneBindingProxy)`
  Check whether the specified binding is valid
- `Remove(inBinding: MovieSceneBindingProxy)`
  Remove the specified binding
- `RemoveTrack(inBinding: MovieSceneBindingProxy, trackToRemove: ref<MovieSceneTrack>)`
  Remove the specified track from this binding
- `SetDisplayName(inBinding: MovieSceneBindingProxy, inDisplayName: string)`
  Set this binding's name
