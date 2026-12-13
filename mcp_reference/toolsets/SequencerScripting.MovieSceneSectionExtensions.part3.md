# SequencerScripting.MovieSceneSectionExtensions (part 3 of 3)

- `SetFloatDefault(channel: MovieSceneNumericChannelDescriptor, inDefaultValue: float)`
  Set the float channel default value
- `SetFloatKeyValue(channel: MovieSceneNumericChannelDescriptor, key: MovieSceneNumericKeyDescriptor, newValue: float)`
  Set a live float key's value
- `SetKeyTime(channel: MovieSceneNumericChannelDescriptor, key: MovieSceneNumericKeyDescriptor, newFrameNumber: FrameNumber, subFrame?: float = 0, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Move a live key to NewFrameNumber. SubFrame is clamped to [0, 1) and ignored for...
- `SetOriginOverrideMask(section: ref<MovieSceneSubSection>, channels: MovieSceneScriptingTransformChannels)`
  Set the transform channels a shot or subsequence section's origin override animates. Only...
- `SetPerlinNoiseParams(section: ref<MovieSceneSection>, channelName: string, params: PerlinNoiseParams)`
  Set the noise parameters of a channel overridden with Perlin noise. All values must be finite...
- `SetPostRollFrames(section: ref<MovieSceneSection>, inPostRollFrames: int)`
  Set non-negative post-roll in tick-resolution frames
- `SetPreRollFrames(section: ref<MovieSceneSection>, inPreRollFrames: int)`
  Set non-negative pre-roll in tick-resolution frames
- `SetRange(section: ref<MovieSceneSection>, startFrame: int, endFrame: int)`
  Set range
- `SetSectionRowIndex(section: ref<MovieSceneSection>, rowIndex: int)`
  Set the zero-based track row. A negative row is invalid, and so is any row but 0 on a track...
- `SetShowCurve(channel: MovieSceneNumericChannelDescriptor, bInShowCurve: bool)`
  Set whether the channel's curve is drawn in the Sequencer track area. The Curve Editor's own...
- `SetSkeletalAnimation(section: ref<MovieSceneSkeletalAnimationSection>, animationAssetPath: string)`
  Assign an animation asset by content path to a skeletal animation section
- `SetStartFrameBounded(section: ref<MovieSceneSection>, bIsBounded: bool)`
  Set start frame bounded
- `SetThumbnailReferenceOffset(section: ref<MovieSceneSection>, offsetSeconds: float)`
  Set the time of a camera cut or cinematic shot section's thumbnail, in seconds from the...
- `SetTransformMask(section: ref<MovieScene3DTransformSection>, channels: MovieSceneScriptingTransformChannels)`
  Set the channels a 3D transform section animates. Disabled channels keep their keys
- `SplitSection(section: ref<MovieSceneSection>, frame: int, bDeleteKeys?: bool = false)`
  Split the section at a display-rate frame strictly inside its range and return the new section...
- `TrimSection(section: ref<MovieSceneSection>, frame: int, bTrimLeft: bool, bDeleteKeys?: bool = false)`
  Move the section's start (bTrimLeft) or exclusive end to a display-rate frame inside its...
