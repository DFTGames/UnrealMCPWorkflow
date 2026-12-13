# SequencerScripting.MovieSceneSequenceExtensions

Reads and edits sequence tracks, bindings, root folders, frame rates and playback bounds.
Playback frames use the sequence display rate with an inclusive start and exclusive end.
Timing changes do not wait for pose evaluation. Selected tools obey the owning asset's
editor access policy; writes also respect scene read-only state.

Call via `call_tool` with `toolset_name="SequencerScripting.MovieSceneSequenceExtensions"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SequencerScripting.MovieSceneSequenceExtensions.<ToolName>", ...]`, several tools per call.

- `AddEmptyBinding(sequence: ref<MovieSceneSequence>, name?: string = "")`
  Add a binding that resolves to nothing, to be assigned an object later, as Sequencer's New...
- `AddMarkedFrameRangeToSequence(sequence: ref<MovieSceneSequence>, startFrame: FrameNumber, endFrame: FrameNumber, timeUnit?: EMovieSceneTimeUnit = "DisplayRate", label?: string = "")`
  Adds a mark or mark range at the given start and end frames with default settings (StartFrame...
- `AddRootFolderToSequence(sequence: ref<MovieSceneSequence>, newFolderName: string)`
  Add a root folder to the given sequence
- `AddTrack(sequence: ref<MovieSceneSequence>, trackType: ref<MovieSceneTrack>)`
  Add a sequence-level track of the specified concrete type. Camera-cut tracks occupy the...
- `AreMarkedFramesShownGlobally(sequence: ref<MovieSceneSequence>)`
  Whether the sequence's marks and mark ranges are also drawn in Sequencer while another...
- `ClearMarkedFramesShownGlobally(sequence: ref<MovieSceneSequence>)`
  Hide the marks and mark ranges of this sequence and of every sub-sequence beneath it, as...
- `DeleteMarkedFrame(sequence: ref<MovieSceneSequence>, deleteIndex: int)`
  Delete the user mark or mark range by index...
- `DeleteMarkedFrames(sequence: ref<MovieSceneSequence>)`
  Delete all user marks and mark ranges
- `FindBindingByName(sequence: ref<MovieSceneSequence>, name: string)`
  Find a binding by its exact internal possessable or spawnable name, which can differ from the...
- `FindBindingByTag(sequence: ref<MovieSceneSequence>, tagName: string)`
  Find the first binding ID stored under a tag, or an invalid ID when absent
- `FindBindingsByTag(sequence: ref<MovieSceneSequence>, tagName: string)`
  Copy all binding IDs stored under a tag
- `FindMarkedFrameByLabel(sequence: ref<MovieSceneSequence>, inLabel: string)`
  Find the user mark or mark range by label...
- `GetBindingID(sequence: ref<MovieSceneSequence>, inBinding: MovieSceneBindingProxy)`
  Get the binding ID for a binding within a sequence. Note:: The resulting binding is only valid...
- `GetBindings(sequence: ref<MovieSceneSequence>)`
  Get all the bindings in this sequence
- `GetClockSource(inSequence: ref<MovieSceneSequence>)`
  Get the clock source for this sequence
- `GetCustomClockSource(sequence: ref<MovieSceneSequence>)`
  Get the actor or asset driving the sequence's custom clock, or None when the sequence does not...
- `GetDisplayRate(sequence: ref<MovieSceneSequence>)`
  Gets this sequence's display rate
- `GetEvaluationType(inSequence: ref<MovieSceneSequence>)`
  Get the evaluation type for this sequence
- `GetMarkedFramesFromSequence(sequence: ref<MovieSceneSequence>, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get the marks and mark ranges for this sequence
- `GetPlaybackEnd(sequence: ref<MovieSceneSequence>)`
  Get playback end of this sequence in display rate resolution
- `GetPlaybackStart(sequence: ref<MovieSceneSequence>)`
  Get playback start of this sequence in display rate resolution
- `GetPortableBindingID(rootSequence: ref<MovieSceneSequence>, destinationSequence: ref<MovieSceneSequence>, inBinding: MovieSceneBindingProxy)`
  Get a portable binding ID for a binding that resides in a different sequence to the one where...
- `GetRootFoldersInSequence(sequence: ref<MovieSceneSequence>)`
  Get the root folders in the provided sequence
- `GetSectionGroup(sequence: ref<MovieSceneSequence>, section: ref<MovieSceneSection>)`
  Return every section grouped with Section, including Section itself, or an empty array when it...
- `GetSectionGroups(sequence: ref<MovieSceneSequence>)`
  List one section from each section group, the first that a track of the sequence holds. Pass...
- `GetSequenceFlags(sequence: ref<MovieSceneSequence>)`
  List the evaluation flags set on the sequence, one entry per flag
- `GetTickResolution(sequence: ref<MovieSceneSequence>)`
  Gets this sequence's tick resolution
