# SequencerScripting.MovieSceneConditionExtensions

Manages runtime evaluation conditions on movie scene sections, tracks, and track rows.
Conditions are returned as editable objects. Setters create a new instance and respect the editor's condition class restrictions.

Call via `call_tool` with `toolset_name="SequencerScripting.MovieSceneConditionExtensions"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SequencerScripting.MovieSceneConditionExtensions.<ToolName>", ...]`, several tools per call.

- `ClearSectionCondition(section: ref<MovieSceneSection>)`
  Remove the condition from this section
- `ClearTrackCondition(track: ref<MovieSceneTrack>)`
  Remove the track-level condition
- `ClearTrackRowCondition(track: ref<MovieSceneTrack>, rowIndex: int)`
  Remove the condition from a specific track row. A row without metadata is left unchanged
- `GetSectionCondition(section: ref<MovieSceneSection>)`
  Get the condition on this section, or nullptr if none is set
- `GetTrackCondition(track: ref<MovieSceneTrack>)`
  Get the track-level condition, or nullptr if none is set
- `GetTrackRowCondition(track: ref<MovieSceneTrack>, rowIndex: int)`
  Get the condition on a specific track row, or nullptr if none is set or the row has no...
- `SetSectionCondition(section: ref<MovieSceneSection>, conditionClass: ref<MovieSceneCondition>)`
  Set a condition on this section by creating a new instance of the given class. Passing a null...
- `SetTrackCondition(track: ref<MovieSceneTrack>, conditionClass: ref<MovieSceneCondition>)`
  Set a track-level condition by creating a new instance of the given class. Passing a null...
- `SetTrackRowCondition(track: ref<MovieSceneTrack>, rowIndex: int, conditionClass: ref<MovieSceneCondition>)`
  Set a condition on a specific track row by creating a new instance of the given class. Passing...
