# SequencerScripting.MovieSceneSectionEasingExtensions

Function library containing easing methods that should be hoisted onto UMovieSceneSections for scripting

Call via `call_tool` with `toolset_name="SequencerScripting.MovieSceneSectionEasingExtensions"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SequencerScripting.MovieSceneSectionEasingExtensions.<ToolName>", ...]`, several tools per call.

- `GetEaseInDuration(section: ref<MovieSceneSection>)`
  Get the effective ease-in duration in tick-resolution frames (not display-rate frames)...
- `GetEaseOutDuration(section: ref<MovieSceneSection>)`
  Get the effective ease-out duration in tick-resolution frames (not display-rate frames)...
- `SetEaseInDuration(section: ref<MovieSceneSection>, inDuration: int)`
  Set manual ease-in duration in tick-resolution frames (not display-rate frames), enabling the...
- `SetEaseOutDuration(section: ref<MovieSceneSection>, inDuration: int)`
  Set manual ease-out duration in tick-resolution frames (not display-rate frames), enabling the...
