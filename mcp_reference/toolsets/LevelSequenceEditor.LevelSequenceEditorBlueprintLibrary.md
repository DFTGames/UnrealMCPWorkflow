# LevelSequenceEditor.LevelSequenceEditorBlueprintLibrary

Level Sequence Editor Blueprint Library

Call via `call_tool` with `toolset_name="LevelSequenceEditor.LevelSequenceEditorBlueprintLibrary"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["LevelSequenceEditor.LevelSequenceEditorBlueprintLibrary.<ToolName>", ...]`, several tools per call.

- `ClearSelectionRange()`
  Clear the focused sequence's selection range as an undoable step, as Clear Selection Range in...
- `CreateLevelSequence(packagePath: string, assetName: string)`
  Create a new Level Sequence asset without allowing an existing asset to be overwritten
- `EmptySelection()`
  Empties the current selection. Does nothing when no Sequencer is open
- `GetCurrentLevelSequence()`
  Get the currently opened root level sequence asset
- `GetDirectlySelectedFolders()`
  Gets only folders explicitly selected in the outliner. Returns an empty array when no...
- `GetFocusedLevelSequence()`
  Get the focused level sequence, which may be a subsequence of the opened root sequence...
- `GetGlobalPosition(timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get the current global playhead position
- `GetLoopMode()`
  Get loop mode (note this is a per user preference)
- `GetPlaybackSpeed()`
  Get playback speed of the current level sequence
- `GetSelectedBindings()`
  Gets the currently selected object bindings for the focused sequence
- `GetSelectedChannels()`
  Gets the currently selected channels
- `GetSelectedFolders()`
  Gets selected folders, including parent folders of selected tracks or bindings. Returns an...
- `GetSelectedSections()`
  Gets the currently selected sections, or an empty array when no Sequencer is open
- `GetSelectedTracks()`
  Gets the currently selected tracks, or an empty array when no Sequencer is open
- `GetSelectionRangeEnd()`
  Get the selection range end frame
- `GetSelectionRangeStart()`
  Get the selection range start frame
- `GetSubSequenceHierarchy()`
  Get the current sub section hierarchy from the current sequence to the section associated with...
- `GetTrackFilterNames()`
  Gets available localized filter display names, or an empty array when no Sequencer is open
- `GetTrackFilterText()`
  Gets the filter bar's search text. Raises an error when no Sequencer is open
- `HasSelectionRange()`
  Whether the focused sequence has a selection range. When it does not, the selection range...
- `IsCameraCutLockedToViewport()`
  Check whether the lock for the viewport to the camera cuts is enabled
- `IsLevelSequenceLocked()`
  Check whether the current level sequence and its descendants are locked for editing
- `IsPlaying()`
  Check whether the sequence is actively playing
- `IsTrackFilterActive(trackFilterName: string)`
  Checks active state by the filter's localized display name. Unknown names and a closed...
- `SelectBindings(objectBindings: [MovieSceneBindingProxy])`
  Adds bindings of the focused sequence to the selection without clearing it. Raises an error...
- `SelectChannels(channels: [SequencerChannelProxy])`
  Adds channels to the selection without clearing it. A channel name matches a channel of the...
- `SelectFolders(folders: [ref<MovieSceneFolder>])`
  Adds folders from the focused sequence to the selection without clearing it. Raises an error...
- `SelectSections(sections: [ref<MovieSceneSection>])`
  Adds sections from the focused sequence to the selection without clearing it. Raises an error...
- `SelectTracks(tracks: [ref<MovieSceneTrack>])`
  Adds tracks from the focused sequence to the selection without clearing it. Raises an error...
- `SetLockLevelSequence(bLock: bool)`
  Sets the lock for the current level sequence and its descendants for editing
- `SetLoopMode(newLoopMode: ESequencerLoopMode)`
  Set loop mode (note this is a per user preference)
- `SetPlaybackSpeed(newPlaybackSpeed: float)`
  Set playback speed of the current level sequence. Negative speeds play in reverse; zero and...
- `SetSelectionRangeEnd(newFrame: int)`
  Set the selection range end frame
- `SetSelectionRangeStart(newFrame: int)`
  Set the selection range start frame
- `SetTrackFilterActive(trackFilterName: string, bActive: bool)`
  Sets the specified track filter to be on or off by display name, ignoring case. Raises an...
- `SetTrackFilterText(filterText: string)`
  Sets the filter bar's search text, as typing in the search box does. An empty string clears...
