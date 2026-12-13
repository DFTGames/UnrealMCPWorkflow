# LevelSequenceEditor.LevelSequenceEditorSubsystem (part 4 of 5)

- `PlayToFrameAsync(frame: int, timeoutSeconds?: float = 120)`
  Play to a frame of the focused sequence, in its local display-rate time, and wait for the...
- `RebindComponent(componentBindings: [MovieSceneBindingProxy], componentName: string)`
  Rebind the component binding to the requested component
- `RefreshCurrentLevelSequenceAsync()`
  Refresh the current sequence and wait for the editor world to tick
- `RefreshThumbnails(sections: [ref<MovieSceneSection>])`
  Redraw the thumbnails of sections that draw them, such as shot and camera cut sections, as a...
- `RemoveActorsFromBinding(actors: [ref<Actor>], objectBinding: MovieSceneBindingProxy)`
  Removes the given actors from the binding. Raises an error when the list is empty or any actor...
- `RemoveAllBindings(objectBinding: MovieSceneBindingProxy)`
  Remove all bound actors from this track
- `RemoveInvalidBindings(objectBinding: MovieSceneBindingProxy)`
  Remove missing objects bound to this track
- `RemoveNodePathsFromNodeGroup(group: ref<MovieSceneNodeGroup>, paths: [string])`
  Remove stored node paths from a Sequencer Group of the focused sequence without resolving...
- `RemoveNodesFromNodeGroup(group: ref<MovieSceneNodeGroup>, nodes: [LevelSequenceOutlinerNodeHandle])`
  Remove nodes from a Sequencer Group of the focused sequence. A node that is not in the group...
- `ReorderNodes(nodes: [LevelSequenceOutlinerNodeHandle])`
  Place nodes among their siblings in the order given, as the outliner's Sort by Selection Order...
- `ReplaceBindingWithActors(actors: [ref<Actor>], objectBinding: MovieSceneBindingProxy)`
  Replaces the binding with the given actors
- `ResetPlaybackContext()`
  Let the open Level Sequence editor choose its world automatically again, from the auto-bind to...
- `RestorePreAnimatedStateAsync()`
  Restore captured pre-animated state and wait for the editor world to tick
- `SaveDefaultSpawnableState(objectBinding: MovieSceneBindingProxy)`
  Save the default state of the spawnable
- `SelectCurveEditorKeys(channel: SequencerChannelProxy, indices: [int])`
  Add the specified key indices to the active Curve Editor selection
- `SetCurveEditorViewMode(viewMode: ESequencerCurveEditorViewMode)`
  Set how the active Sequencer's Curve Editor lays out its curves
- `SetEmulatedNetworkMask(networkMask: EMovieSceneServerClientMask)`
  Set the network mode the active Sequencer's root sequence emulates during playback and...
- `SetEmulatedNetworkMaskAsync(networkMask: EMovieSceneServerClientMask)`
  Set the network mode the active Sequencer's root sequence emulates during playback and wait...
- `SetFilmOverlay(viewport: LevelSequenceCinematicViewport, overlayName: string)`
  Show one of GetFilmOverlayNames in a Cinematic Viewport, or None for no composition overlay...
- `SetFilmOverlayFrameEnabled(frameName: string, bEnabled: bool)`
  Enable or disable a frame overlay, which every Cinematic Viewport shows while it is enabled...
- `SetFilmOverlayFrameTint(frameName: string, tint: LinearColor)`
  Set the color a frame overlay draws with. Raises when the name is unknown
- `SetFilmOverlayTint(viewport: LevelSequenceCinematicViewport, tint: LinearColor)`
  Set the tint a Cinematic Viewport applies to the composition overlay it shows, like the Film...
- `SetLetterboxAspectRatio(width: float, height: float)`
  Set the width and height terms of the ratio the LetterBox frame overlay masks the viewport to...
- `SetLockCameraCutToViewportAsync(bLock: bool)`
  Set camera-cut viewport locking and wait for evaluation
- `SetNodeDeactivated(nodes: [LevelSequenceOutlinerNodeHandle], bDeactivated: bool)`
  Set Node Deactivated
- `SetNodeExpanded(nodes: [LevelSequenceOutlinerNodeHandle], bExpanded: bool)`
  Set Node Expanded
- `SetNodeGroupFilterEnabled(group: ref<MovieSceneNodeGroup>, bEnabled: bool)`
  Filter the outliner to the members of a Sequencer Group, as the Group Manager's filter toggle...
- `SetNodeGroupName(group: ref<MovieSceneNodeGroup>, name: string)`
  Rename a Sequencer Group of the focused sequence. Name is stored without surrounding...
