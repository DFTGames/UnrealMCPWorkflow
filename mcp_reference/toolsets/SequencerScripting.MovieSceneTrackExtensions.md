# SequencerScripting.MovieSceneTrackExtensions

Creates, lists, and removes sections owned by movie scene tracks.
Section operations reject invalid inputs and inaccessible assets; transactions are caller-owned.

Call via `call_tool` with `toolset_name="SequencerScripting.MovieSceneTrackExtensions"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SequencerScripting.MovieSceneTrackExtensions.<ToolName>", ...]`, several tools per call.

- `AddSection(track: ref<MovieSceneTrack>)`
  Add a new section to this track
- `AddSectionOfClass(track: ref<MovieSceneTrack>, sectionClass: ref<MovieSceneSection>)`
  Add a new section of SectionClass to this track and return it, as the track's add-section menu...
- `GetBlenderSystem(track: ref<MovieSceneTrack>)`
  Get the system that blends the track's overlapping sections. Raises for a track without a...
- `GetCameraCutAutoArrangeSections(track: ref<MovieSceneCameraCutTrack>)`
  Whether camera cut sections auto-arrange to fill gaps. Stays true on a track with more than...
- `GetCameraCutCanBlend(track: ref<MovieSceneCameraCutTrack>)`
  Whether overlapping camera cut sections blend between their cameras
- `GetDisplayName(track: ref<MovieSceneTrack>)`
  Get this track's display name
- `GetSectionToKey(track: ref<MovieSceneTrack>)`
  Get the section to key for this track
- `GetSections(track: ref<MovieSceneTrack>)`
  Access all this track's sections
- `GetSupportedBlenderSystems(track: ref<MovieSceneTrack>)`
  List the blender systems the track can use. Raises for a track without a choice of blender
- `IsDeactivated(track: ref<MovieSceneTrack>)`
  Get whether this track has been deactivated, which is the state saved with the asset. Local...
- `IsRowDeactivated(track: ref<MovieSceneTrack>, rowIndex: int)`
  Get whether a row of this track has been deactivated, which is the state saved with the asset...
- `RemoveSection(track: ref<MovieSceneTrack>, section: ref<MovieSceneSection>)`
  Remove the specified section
- `SetBlenderSystem(track: ref<MovieSceneTrack>, blenderSystem: ref<MovieSceneBlenderSystem>)`
  Set the system that blends the track's overlapping sections. Must be one of...
- `SetCameraCutAutoArrangeSections(track: ref<MovieSceneCameraCutTrack>, bAutoArrangeSections: bool)`
  Set whether camera cut sections auto-arrange. Enabling it on a single-row track closes gaps...
- `SetCameraCutCanBlend(track: ref<MovieSceneCameraCutTrack>, bCanBlend: bool)`
  Set whether overlapping camera cut sections blend. Disabling it removes section overlaps and...
- `SetDisplayName(track: ref<MovieSceneTrack>, inName: string)`
  Set this track's display name
