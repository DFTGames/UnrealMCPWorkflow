# ControlRigEditor.ControlRigSequencerEditorLibrary (part 9 of 18)

- `GetLocalControlRigVector2D(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frame: FrameNumber, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get ControlRig Control's Vector2D value at a specific time
- `GetLocalControlRigVector2Ds(levelSequence: ref<LevelSequence>, controlRig: ref<ControlRig>, controlName: string, frames: [FrameNumber], timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Get ControlRig Control's Vector2D values at specific times
- `GetOrCreateLinkedAnimTrack(inBinding: MovieSceneBindingProxy)`
  Find or create the linked animation track for the given binding. Same as Configure AutoBake in...
- `GetSelectedControlRigControls(controlRig: ref<ControlRig>)`
  Get the names of a Control Rig's selected controls
- `GetSelectionSetActors()`
  Get the actors selection sets act on in the focused level sequence. Raises a script error if...
- `GetSelectionSetInfos()`
  Get the selection sets of the level sequence focused in Sequencer, sorted by row. Raises a...
- `GetSelectionSets(bAddIfDoesNotExist?: bool = true)`
  Get the selection sets of the level sequence open in Sequencer. With the default...
- `GetSkeletalMeshComponentWorldTransform(levelSequence: ref<LevelSequence>, skeletalMeshComponent: ref<SkeletalMeshComponent>, frame: FrameNumber, timeUnit?: EMovieSceneTimeUnit = "DisplayRate", referenceName?: string = "None")`
  Get SkeletalMeshComponent World Transform at a specific time
- `GetSkeletalMeshComponentWorldTransforms(levelSequence: ref<LevelSequence>, skeletalMeshComponent: ref<SkeletalMeshComponent>, frames: [FrameNumber], timeUnit?: EMovieSceneTimeUnit = "DisplayRate", referenceName?: string = "None")`
  Get SkeletalMeshComponents World Transforms at specific times. The scene is evaluated at its...
- `GetSkeletalMeshComponentWorldTransformsAsync(levelSequence: ref<LevelSequence>, skeletalMeshComponent: ref<SkeletalMeshComponent>, frames: [FrameNumber], timeUnit?: EMovieSceneTimeUnit = "DisplayRate", referenceName?: string = "None")`
  GetSkeletalMeshComponentWorldTransforms read after the next editor world tick. See...
- `GetSpaceChannel(inSequence: ref<MovieSceneSequence>, inControlRig: ref<ControlRig>, inControlName: string, bCreateIfNeeded?: bool = true)`
  Get the space channel for the specified control rig and control name. Spaces always live on...
- `GetVisibleControlRigs()`
  Get the Control Rigs shown by Animation Mode in the level editor. Requires Animation Mode to...
- `GetWorldSpaceReferenceKey()`
  Get the key that names world space, for use as a space in SetControlRigSpace
- `HasControlRigPoseInClipboard()`
  Whether Animation Mode's pose clipboard holds a saved pose. Raises a script error if Animation...
- `HasControlRigWorldPoseInClipboard()`
  Whether Animation Mode's world pose clipboard holds a saved pose...
- `HideAllControls(inSection: ref<MovieSceneSection>)`
  Mask out every control on the section so none of them are animated
