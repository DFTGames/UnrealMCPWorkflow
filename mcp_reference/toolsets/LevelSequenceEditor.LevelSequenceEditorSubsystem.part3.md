# LevelSequenceEditor.LevelSequenceEditorSubsystem (part 3 of 5)

- `GetOutlinerChildren(node: LevelSequenceOutlinerNodeHandle, typeFilter?: string = "")`
  Get immediate children with a unique path, optionally matching a node type name
- `GetOutlinerNodes()`
  List addressable nodes in tree order, including their current labels and types. Nodes that...
- `GetOutlinerPaths()`
  List the unique node paths in tree order; paths shared by several nodes are omitted
- `GetOutlinerSelection()`
  Get selected nodes that have a unique path
- `GetOutlinerTree()`
  Snapshot the whole hierarchy in tree order, with parent indices into the returned array...
- `GetPinnedNodes()`
  Get Pinned Nodes
- `GetPlaybackContext()`
  Get the world and actor the open Level Sequence editor currently evaluates in. Raises when no...
- `GetPlaybackContextOptions()`
  List the worlds and actors the open Level Sequence editor can evaluate in, as its world picker...
- `GetPreviewLanguage(sequence: ref<MovieSceneSequence>)`
  The culture this sequence previews localized assets in, or empty when its sections preview...
- `GetSafeFrameSize(frameName: string)`
  The inset of a safe frame overlay as a percentage of the viewport. Raises when the name is not...
- `GetSectionsForNodes(nodes: [LevelSequenceOutlinerNodeHandle])`
  Collect unique sections from these nodes and their descendants without changing selection
- `GetSoloedNodes()`
  Get Soloed Nodes
- `IsCinematicViewportOpen()`
  Whether a level editor viewport is currently a Cinematic Viewport
- `IsCurveEditorOpen()`
  Report whether the active Sequencer's Curve Editor is open
- `IsCurvePinned(channel: SequencerChannelProxy)`
  Report whether a channel's curve is pinned in the active Sequencer's Curve Editor
- `IsCurveShown(channel: SequencerChannelProxy)`
  Report whether a channel's curve is displayed in the active Curve Editor
- `IsFilmOverlayFrameEnabled(frameName: string)`
  Whether a frame overlay is enabled. Raises when the name is unknown
- `IsNodeExpanded(node: LevelSequenceOutlinerNodeHandle)`
  Is Node Expanded
- `IsNodeExpandedByPath(path: string)`
  Read expansion state; missing or ambiguous paths raise an error
- `IsNodeGroupFilterEnabled(group: ref<MovieSceneNodeGroup>)`
  Whether the outliner is filtered to the members of a Sequencer Group
- `IsNodeHidden(node: LevelSequenceOutlinerNodeHandle)`
  Whether the node is hidden, through SetNodeHidden on it or on an ancestor
- `IsNodeIsolated(node: LevelSequenceOutlinerNodeHandle)`
  Whether the node is isolated, through SetNodeIsolated on it or on an ancestor
- `IsViewportSelectionLimited()`
  Whether the active Sequencer limits viewport selection to the objects it binds, as its Limit...
- `OpenCinematicViewport()`
  Switch the active level editor viewport to the Cinematic Viewport type unless one is already...
- `OpenCurveEditor()`
  Open the Curve Editor for the active Sequencer. Requires an active Sequencer
- `OpenLevelSequenceAsync(sequence: ref<LevelSequence>)`
  Open a sequence and wait for its first editor world evaluation. Fails for sequences hidden...
- `PasteBindingsFromText(textToImport: string, pasteBindingsParams: MovieScenePasteBindingsParams)`
  Paste bindings and return the new objects, raising a script error if nothing was pasted. Empty...
- `PasteFoldersFromText(textToImport: string, pasteFoldersParams: MovieScenePasteFoldersParams)`
  Paste folders and return the new objects, raising a script error if nothing was pasted. Empty...
- `PasteSectionsFromText(textToImport: string, pasteSectionsParams: MovieScenePasteSectionsParams)`
  Paste sections and return the new objects, raising a script error if nothing was pasted. Empty...
- `PasteTracksFromText(textToImport: string, pasteTracksParams: MovieScenePasteTracksParams)`
  Paste tracks and return the new objects, raising a script error if nothing was pasted. Empty...
- `PauseAsync()`
  Pause playback and wait for the stopped pose to evaluate
- `PinCurve(channel: SequencerChannelProxy, bPin: bool)`
  Pin or unpin a channel's curve in the active Sequencer's open Curve Editor tree, as the pin...
- `PlayAsync()`
  Start playback and wait for the editor world to evaluate
