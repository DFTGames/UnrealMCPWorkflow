# SequencerScripting.MovieSceneSectionExtensions (part 2 of 3)

- `GetNumericChannels(section: ref<MovieSceneSection>)`
  Get the section's float channels followed by its double channels. Raises and returns an empty...
- `GetOriginOverrideMask(section: ref<MovieSceneSubSection>)`
  Get the transform channels a shot or subsequence section's origin override animates. Scale and...
- `GetOverriddenChannelNames(section: ref<MovieSceneSection>)`
  List the names of the section's channels that are replaced by a procedural override, such as...
- `GetPerlinNoiseParams(section: ref<MovieSceneSection>, channelName: string)`
  Get the noise parameters of a channel overridden with Perlin noise. Frequency is in peaks per...
- `GetPostRollFrames(section: ref<MovieSceneSection>)`
  Return the section's post-roll in tick-resolution frames
- `GetPreRollFrames(section: ref<MovieSceneSection>)`
  Return the section's pre-roll in tick-resolution frames
- `GetSectionRowIndex(section: ref<MovieSceneSection>)`
  Get the zero-based track row
- `GetShowCurve(channel: MovieSceneNumericChannelDescriptor)`
  Whether the channel's curve is drawn in the Sequencer track area, the Show Curve entry under...
- `GetSkeletalAnimationMatchSettings(section: ref<MovieSceneSkeletalAnimationSection>)`
  Get the settings the section was last matched with. BoneName is None when the section is not...
- `GetStartFrame(section: ref<MovieSceneSection>)`
  Get the inclusive start in display-rate frames, rounded down. Raises a script error and...
- `GetThumbnailReferenceOffset(section: ref<MovieSceneSection>)`
  Get the time of a camera cut or cinematic shot section's thumbnail, in seconds from the...
- `GetTransformMask(section: ref<MovieScene3DTransformSection>)`
  Get the channels a 3D transform section animates
- `HasDefault(channel: MovieSceneNumericChannelDescriptor)`
  Whether this channel has a default value
- `HasEndFrame(section: ref<MovieSceneSection>)`
  Has end frame
- `HasStartFrame(section: ref<MovieSceneSection>)`
  Has start frame
- `IsDeactivated(section: ref<MovieSceneSection>)`
  Get whether this section is skipped during evaluation because it is inactive, or because its...
- `MatchSkeletalAnimationSection(section: ref<MovieSceneSkeletalAnimationSection>, settings: MovieSceneSkeletalAnimationMatchSettings, frame: int)`
  Offset the section's root motion so Settings.BoneName lines up with the previous or next...
- `RemoveChannelKeyAtFrame(section: ref<MovieSceneSection>, channelName: string, frame: int)`
  Remove the first key in a display-rate frame, including its subframes. Returns false if no key...
- `RemoveChannelOverride(section: ref<MovieSceneSection>, channelName: string)`
  Remove the named channel's override so its keys animate it again. Raises when the channel is...
- `RemoveDefault(channel: MovieSceneNumericChannelDescriptor)`
  Clear the channel's default value
- `RemoveKey(channel: MovieSceneNumericChannelDescriptor, key: MovieSceneNumericKeyDescriptor)`
  Remove a key only if its complete channel identity and live key handle match
- `SetBlendType(section: ref<MovieSceneSection>, inBlendType: EMovieSceneBlendType)`
  Set a blend type supported by the section's track
- `SetCameraCutBinding(section: ref<MovieSceneCameraCutSection>, cameraBinding: MovieSceneBindingProxy, rootSequence?: ref<MovieSceneSequence> = null)`
  Assign a camera binding. Supply RootSequence for a binding in another sequence; instances must...
- `SetCompletionMode(section: ref<MovieSceneSection>, inCompletionMode: EMovieSceneCompletionMode)`
  Set how the section's animated state is handled after evaluation
- `SetDoubleDefault(channel: MovieSceneNumericChannelDescriptor, inDefaultValue: float)`
  Set the double channel default value
- `SetDoubleKeyValue(channel: MovieSceneNumericChannelDescriptor, key: MovieSceneNumericKeyDescriptor, newValue: float)`
  Set a live double key's value at double precision
- `SetEndFrameBounded(section: ref<MovieSceneSection>, bIsBounded: bool)`
  Set end frame bounded
