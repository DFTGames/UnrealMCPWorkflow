# LevelSequenceEditor.LevelSequenceEditorSubsystem (part 2 of 5)

- `FixActorReferences()`
  Attempts to automatically fix up broken actor references in the current scene
- `FocusLevelSequenceAsync(subSection: ref<MovieSceneSubSection>)`
  Focus a sub-sequence and wait for its editor world evaluation. Fails for sub-sequences hidden...
- `FocusParentSequenceAsync()`
  Focus the parent sequence and wait for its editor world evaluation. Fails when the parent is...
- `ForceUpdateAsync()`
  Evaluate the current sequence and wait for bound skeletal meshes to refresh
- `FrameAllCurves()`
  Frame the active Sequencer's open Curve Editor on its time bounds and the values of every...
- `FrameCurveEditorSelection()`
  Frame the keys selected in the active Sequencer's open Curve Editor
- `GetActiveCinematicViewport()`
  The active Cinematic Viewport, or the first one in the level editor's viewport order, by tab...
- `GetBoundObjectsForBinding(binding: MovieSceneBindingProxy)`
  Resolve a binding in the active editor's focused sequence context. Cross-sequence bindings...
- `GetCurveEditorChannelsWithSelectedKeys()`
  Return channel proxies containing selected Curve Editor keys
- `GetCurveEditorPinnedChannels()`
  Return the channels whose curves are pinned in the active Sequencer's Curve Editor
- `GetCurveEditorSelectedKeys(channel: SequencerChannelProxy)`
  Return selected key indices for a channel proxy in the active Curve Editor
- `GetCurveEditorViewMode()`
  Report how the active Sequencer's Curve Editor lays out its curves
- `GetCustomBindingObjects(objectBinding: MovieSceneBindingProxy)`
  In the case that the given binding proxy holds custom bindings, returns an array of the...
- `GetCustomBindingType(objectBinding: MovieSceneBindingProxy)`
  Returns the custom binding type for the given binding, or nullptr for possessables
- `GetCustomBindingsOfType(customBindingType: ref<MovieSceneCustomBinding>)`
  Returns all of the bindings in the sequence of the given custom type
- `GetDeactivatedNodes()`
  Get Deactivated Nodes
- `GetEmulatedNetworkMask()`
  The network mode the active Sequencer's root sequence emulates during playback. Session state;...
- `GetEnabledFilmOverlayFrames()`
  The frame overlays currently enabled
- `GetFilmOverlay(viewport: LevelSequenceCinematicViewport)`
  The composition overlay of a Cinematic Viewport, or None when it shows none. Raises when the...
- `GetFilmOverlayFrameNames()`
  Names of the frame overlays, such as TitleSafe and LetterBox, any number of which every...
- `GetFilmOverlayFrameTint(frameName: string)`
  The color a frame overlay draws with. Raises when the name is unknown
- `GetFilmOverlayNames()`
  Names of the composition overlays a Cinematic Viewport shows one of at a time, such as Grid3x3
- `GetFilmOverlayTint(viewport: LevelSequenceCinematicViewport)`
  The tint a Cinematic Viewport applies to the composition overlay it shows. Raises when the...
- `GetHiddenNodes()`
  Nodes hidden through SetNodeHidden, without the descendants hidden with them
- `GetIsolatedNodes()`
  Nodes isolated through SetNodeIsolated, without the descendants shown with them
- `GetLetterboxAspectRatio()`
  The width and height terms of the ratio the LetterBox frame overlay masks the viewport to, as...
- `GetLockedNodes()`
  Get Locked Nodes
- `GetMutedNodes()`
  Get Muted Nodes
- `GetNodeGroupName(group: ref<MovieSceneNodeGroup>)`
  Get Node Group Name
- `GetNodeGroupNodes(group: ref<MovieSceneNodeGroup>)`
  The members of a Sequencer Group that the outliner currently shows with a unique path, in tree...
- `GetNodeGroupPaths(group: ref<MovieSceneNodeGroup>)`
  Every node path stored in a Sequencer Group, in stored order, including paths of nodes the...
- `GetNodeGroups()`
  The Sequencer Groups of the focused sequence, as the Group Manager lists them
- `GetNodeLabel(node: LevelSequenceOutlinerNodeHandle)`
  Get Node Label
- `GetNumBufferedCurves()`
  Return the number of curves buffered in the active Sequencer's Curve Editor
- `GetOpenCinematicViewports()`
  The Cinematic Viewports the level editor shows, in its viewport order, by tab then slot
