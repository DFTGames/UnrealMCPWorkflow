# LevelSequenceEditor.LevelSequenceEditorSubsystem (part 5 of 5)

- `SetNodeHidden(nodes: [LevelSequenceOutlinerNodeHandle], bHidden: bool)`
  Hide nodes from the outliner, or show nodes hidden this way again. Hiding a node hides its...
- `SetNodeIsolated(nodes: [LevelSequenceOutlinerNodeHandle], bIsolated: bool)`
  Isolate nodes so the outliner shows only isolated nodes with their ancestors and descendants...
- `SetNodeLocked(nodes: [LevelSequenceOutlinerNodeHandle], bLocked: bool)`
  Set Node Locked
- `SetNodeMuted(nodes: [LevelSequenceOutlinerNodeHandle], bMuted: bool)`
  Set Node Muted
- `SetNodePinned(nodes: [LevelSequenceOutlinerNodeHandle], bPinned: bool)`
  Set Node Pinned
- `SetNodeSolo(nodes: [LevelSequenceOutlinerNodeHandle], bSoloed: bool)`
  Set Node Solo
- `SetNodesExpandedByPath(paths: [string], bExpanded: bool)`
  Expand or collapse paths atomically. Missing or ambiguous paths raise an error
- `SetOutlinerSelection(nodes: [LevelSequenceOutlinerNodeHandle])`
  Clears selection when Nodes is empty. All handles must resolve before selection changes
- `SetPlaybackContext(world: ref<World>, client?: ref<Actor> = null)`
  Evaluate the open Level Sequence editor in World, previewing through Client, which must match...
- `SetPlayheadFrameAsync(frame: int)`
  Move the global playhead to a frame of the root sequence, in its display rate, after pending...
- `SetPreviewLanguage(sequence: ref<MovieSceneSequence>, culture: string)`
  Set the culture, such as "fr", whose localized sounds and animations this sequence's own...
- `SetSafeFrameSize(frameName: string, sizePercentage: int)`
  Set the inset of a safe frame overlay, from 1 to 99 percent of the viewport. Raises when the...
- `SetViewportSelectionLimited(bLimited: bool)`
  Limit viewport selection to the objects the active Sequencer binds, or lift the limit, like...
- `ShowAllNodes()`
  Show every hidden and isolated node again, as the filter bar's Show All Tracks does
- `ShowCurve(channel: SequencerChannelProxy, bShowCurve: bool)`
  Show or hide a channel's curve in the active Curve Editor
- `SortAllCurveEditorNodes()`
  Sort the items of the active Sequencer's open Curve Editor tree
- `SortAllNodes()`
  Sort every node by type and then by label, discarding stored sorting orders, as Sequencer's...
- `SortNodesByStartTime(nodes: [LevelSequenceOutlinerNodeHandle], bDescending?: bool = false)`
  Sort nodes among their siblings by the start of their earliest section, as the outliner's Sort...
- `SwapBufferedCurves()`
  Apply the buffered curves as ApplyBufferedCurves does, and buffer each selected curve's...
- `WaitForEvaluationAsync(timeoutSeconds?: float = 10)`
  Wait for a complete editor world tick after this call. TimeoutSeconds must be positive
