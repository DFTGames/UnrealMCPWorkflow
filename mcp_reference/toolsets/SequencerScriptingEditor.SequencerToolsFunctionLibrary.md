# SequencerScriptingEditor.SequencerToolsFunctionLibrary

This is a set of helper functions to access various parts of the Sequencer API via Python. Because Sequencer itself is not suitable for exposing, most functionality
gets wrapped by UObjects that have an easier API to work with. This UObject provides access to these wrapper UObjects where needed.

Call via `call_tool` with `toolset_name="SequencerScriptingEditor.SequencerToolsFunctionLibrary"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SequencerScriptingEditor.SequencerToolsFunctionLibrary.<ToolName>", ...]`, several tools per call.

- `ExportAnimSequence(world: ref<World>, sequence: ref<LevelSequence>, animSequence: ref<AnimSequence>, exportOptions: ref<AnimSeqExportOption>, binding: MovieSceneBindingProxy, bCreateLink: bool)`
  Export Passed in Binding as an Anim Sequence. Note use this when you want to export without an...
- `ExportLevelSequenceEDL(sequence: ref<LevelSequence>, saveFilename: string, handleFrames?: int = 8, movieExtension?: string = ".avi")`
  Export a level sequence's cinematic shot track to an Edit Decision List (EDL) file. Audio...
- `ExportLevelSequenceFBX(inParams: SequencerExportFBXParams)`
  Export bindings and tracks to an FBX file
- `ExportLevelSequenceFCPXML(sequence: ref<LevelSequence>, saveFilename: string, filenameFormat?: string = "{shot_name}", resX?: int = 1280, resY?: int = 720, handleFrames?: int = 8, movieExtension?: string = ".avi")`
  Export a level sequence's cinematic shot and audio tracks to a Final Cut Pro 7 XML file
- `GetAnimSequenceLinkFromLevelSequence(inLevelSequence: ref<LevelSequence>)`
  Get the links to the anim sequences if they exist on this level sequence
- `GetLevelSequenceLinkFromAnimSequence(inAnimSequence: ref<AnimSequence>)`
  Get the link to the level sequence if it exists on this anim sequence
- `ImportAnimSequenceTransforms(transformTrack: ref<MovieScene3DTransformTrack>, animSequence: ref<AnimSequence>, startFrame: FrameNumber, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Imports an Anim Sequence's root bone animation as keys on a new additive section of a...
- `ImportLevelSequenceEDL(sequence: ref<LevelSequence>, importFilename: string)`
  Import an Edit Decision List (EDL) file onto a level sequence's cinematic shot track, as one...
- `ImportLevelSequenceFBX(inWorld: ref<World>, inSequence: ref<LevelSequence>, inBindings: [MovieSceneBindingProxy], inImportFBXSettings: ref<MovieSceneUserImportFBXSettings>, inImportFilename: string, actorContext?: ref<LevelSequenceActor> = null)`
  Import animation and cameras from an FBX file onto bindings of a level sequence, as one...
- `ImportLevelSequenceFCPXML(sequence: ref<LevelSequence>, importFilename: string)`
  Import a Final Cut Pro 7 XML file onto a level sequence's cinematic shot and audio tracks, as...
- `LinkAnimSequence(sequence: ref<LevelSequence>, animSequence: ref<AnimSequence>, exportOptions: ref<AnimSeqExportOption>, binding: MovieSceneBindingProxy)`
  Links a LevelSequence's SkeletalMesh binding to an existing anim sequence. Both assets must be...
