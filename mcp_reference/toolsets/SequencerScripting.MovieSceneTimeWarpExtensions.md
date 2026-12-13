# SequencerScripting.MovieSceneTimeWarpExtensions

Function library containing methods that relate to time-warp within Sequencer

Call via `call_tool` with `toolset_name="SequencerScripting.MovieSceneTimeWarpExtensions"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SequencerScripting.MovieSceneTimeWarpExtensions.<ToolName>", ...]`, several tools per call.

- `GetCustomTimeWarpClass(section: ref<MovieSceneSection>)`
  Get the class of a section's custom time warp, or None when the section does not use one
- `GetSectionPlayRate(section: ref<MovieSceneSection>)`
  Get a section's fixed play rate. Returns 0 for a section held on a fixed time. Raises when the...
- `GetTimeWarpClasses()`
  List the custom time warp classes that SetCustomTimeWarp accepts, such as the play rate curve...
- `GetTimeWarpType(section: ref<MovieSceneSection>)`
  Get the kind of time warp a section uses. Raises for a section without a time warp
- `SetCustomTimeWarp(section: ref<MovieSceneSection>, timeWarpClass: ref<MovieSceneTimeWarpGetter>)`
  Replace a section's time warp with a new custom time warp of TimeWarpClass, initialized the...
- `SetSectionPlayRate(section: ref<MovieSceneSection>, playRate: float)`
  Give a section a fixed play rate, replacing any custom time warp. A rate of 0 holds the...
