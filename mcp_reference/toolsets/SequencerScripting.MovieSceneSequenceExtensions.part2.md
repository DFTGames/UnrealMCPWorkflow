# SequencerScripting.MovieSceneSequenceExtensions (part 2 of 2)

- `GetTracks(sequence: ref<MovieSceneSequence>)`
  Get the sequence's root tracks, including its camera-cut track. Tracks attached to object...
- `GetViewRangeEnd(inSequence: ref<MovieSceneSequence>)`
  Get the sequence view range end in seconds
- `GetViewRangeStart(inSequence: ref<MovieSceneSequence>)`
  Get the sequence view range start in seconds
- `GetWorkRangeEnd(inSequence: ref<MovieSceneSequence>)`
  Get the sequence work range end in seconds
- `GetWorkRangeStart(inSequence: ref<MovieSceneSequence>)`
  Get the sequence work range start in seconds
- `GroupSections(sequence: ref<MovieSceneSequence>, sections: [ref<MovieSceneSection>])`
  Group sections so that moving one moves them all, merging any groups they already belong to...
- `IsPlaybackRangeLocked(sequence: ref<MovieSceneSequence>)`
  Is playback ranged locked
- `RemoveRootFolderFromSequence(sequence: ref<MovieSceneSequence>, folder: ref<MovieSceneFolder>)`
  Remove a root folder from the given sequence. Will throw an exception if the specified folder...
- `RemoveTrack(sequence: ref<MovieSceneSequence>, track: ref<MovieSceneTrack>)`
  Remove a root or binding track owned by this sequence. Returns false for a track this sequence...
- `SetClockSource(inSequence: ref<MovieSceneSequence>, inClockSource: EUpdateClockSource)`
  Set the clock source for this sequence
- `SetCustomClockSource(sequence: ref<MovieSceneSequence>, clockSource: ref<Object>)`
  Drive the sequence's playback from ClockSource, as the Custom clock source picker does: an...
- `SetDisplayRate(sequence: ref<MovieSceneSequence>, displayRate: FrameRate)`
  Sets this sequence's display rate
- `SetEvaluationType(inSequence: ref<MovieSceneSequence>, inEvaluationType: EMovieSceneEvaluationType)`
  Set the evaluation type for this sequence
- `SetMarkedFramesShownGlobally(sequence: ref<MovieSceneSequence>, bShow: bool)`
  Show or hide the sequence's marks and mark ranges in Sequencer while another sequence in the...
- `SetPlaybackEnd(sequence: ref<MovieSceneSequence>, endFrame: int)`
  Set playback end of this sequence
- `SetPlaybackRange(sequence: ref<MovieSceneSequence>, startFrame: int, endFrame: int)`
  Set both playback bounds atomically in display-rate frames. The start is inclusive and the end...
- `SetPlaybackRangeLocked(sequence: ref<MovieSceneSequence>, bInLocked: bool)`
  Set playback range locked...
- `SetPlaybackStart(sequence: ref<MovieSceneSequence>, startFrame: int)`
  Set playback start of this sequence
- `SetSequenceFlag(sequence: ref<MovieSceneSequence>, flag: EMovieSceneSequenceFlags, bEnabled: bool)`
  Set or clear one evaluation flag. Set Volatile on any sequence that will be changed...
- `SetTickResolution(sequence: ref<MovieSceneSequence>, tickResolution: FrameRate)`
  Sets this sequence's tick resolution and migrates frame times
- `SetViewRange(sequence: ref<MovieSceneSequence>, startTimeInSeconds: float, endTimeInSeconds: float)`
  Set both view range bounds atomically in seconds. Requires finite bounds with start before end
- `SetWorkRange(sequence: ref<MovieSceneSequence>, startTimeInSeconds: float, endTimeInSeconds: float)`
  Set both work range bounds atomically in seconds. Requires finite bounds with start before end
- `UngroupSection(sequence: ref<MovieSceneSequence>, section: ref<MovieSceneSection>)`
  Remove a section from its group. Raises when the section is not grouped. A group left with one...
