# SequencerScripting.MovieSceneDoubleVectorTrackExtensions

Function library containing methods that should be hoisted onto UMovieSceneDoubleVectorTrack for scripting.
A double vector track created from script has no channel count; set it before adding a section.
Null inputs and inaccessible assets raise script errors.

Call via `call_tool` with `toolset_name="SequencerScripting.MovieSceneDoubleVectorTrackExtensions"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SequencerScripting.MovieSceneDoubleVectorTrackExtensions.<ToolName>", ...]`, several tools per call.

- `GetNumChannelsUsed(track: ref<MovieSceneDoubleVectorTrack>)`
  Get the number of channels used for this track
- `SetNumChannelsUsed(track: ref<MovieSceneDoubleVectorTrack>, inNumChannelsUsed: int)`
  Set the number of channels used for this track
