# SequencerScripting.MovieScenePropertyTrackExtensions

Function library containing methods that should be hoisted onto UMovieScenePropertyTrack for scripting

Call via `call_tool` with `toolset_name="SequencerScripting.MovieScenePropertyTrackExtensions"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SequencerScripting.MovieScenePropertyTrackExtensions.<ToolName>", ...]`, several tools per call.

- `GetEnumTrackEnum(track: ref<MovieSceneEnumTrack>)`
  Get the enum whose values an enum track animates, or None when it has not been set. Raises if...
- `SetByteTrackEnum(track: ref<MovieSceneByteTrack>, inEnum: ref<Enum>)`
  Set this byte track's enum
- `SetEnumTrackEnum(track: ref<MovieSceneEnumTrack>, inEnum: ref<Enum>)`
  Set the enum whose values an enum track animates, including on its existing sections. Keys are...
- `SetPropertyNameAndPath(track: ref<MovieScenePropertyTrack>, inPropertyName: string, inPropertyPath: string)`
  Set this track's property name and path
