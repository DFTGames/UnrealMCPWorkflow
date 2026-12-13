# SequencerScripting.MovieSceneFloatVectorTrackExtensions

Function library containing methods that should be hoisted onto UMovieSceneFloatVectorTrack for scripting.
A float vector track created from script has no channel count; set it before adding a section.
Null inputs and inaccessible assets raise script errors.

Call via `call_tool` with `toolset_name="SequencerScripting.MovieSceneFloatVectorTrackExtensions"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SequencerScripting.MovieSceneFloatVectorTrackExtensions.<ToolName>", ...]`, several tools per call.

- `GetNumChannelsUsed(track: ref<MovieSceneFloatVectorTrack>)`
  Get the number of channels used for this track
- `SetNumChannelsUsed(track: ref<MovieSceneFloatVectorTrack>, inNumChannelsUsed: int)`
  Set the number of channels used for this track
