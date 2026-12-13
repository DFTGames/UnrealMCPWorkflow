# SequencerScripting.MovieSceneEventTrackExtensions

Function library containing methods that should be hoisted onto UMovieSceneEventTrack for scripting

Call via `call_tool` with `toolset_name="SequencerScripting.MovieSceneEventTrackExtensions"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SequencerScripting.MovieSceneEventTrackExtensions.<ToolName>", ...]`, several tools per call.

- `AddEventRepeaterSection(inTrack: ref<MovieSceneEventTrack>)`
  Create a new event repeater section for the given track
- `AddEventTriggerSection(inTrack: ref<MovieSceneEventTrack>)`
  Create a new event trigger section for the given track
