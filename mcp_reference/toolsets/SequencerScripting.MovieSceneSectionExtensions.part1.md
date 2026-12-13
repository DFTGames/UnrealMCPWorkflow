# SequencerScripting.MovieSceneSectionExtensions

Reads and edits section channels, keys, ranges and evaluation settings. Range frames use the owning movie scene's
display rate; pre-roll and post-roll use its tick resolution. Bound changes use its playback range;
transactions are caller-owned.

Call via `call_tool` with `toolset_name="SequencerScripting.MovieSceneSectionExtensions"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SequencerScripting.MovieSceneSectionExtensions.<ToolName>", ...]`, several tools per call.

- `AddBoolKey(section: ref<MovieSceneSection>, channelName: string, frame: int, value: bool)`
  Add a bool key to the unique matching bool channel, including an unnamed one. Replaces a key...
- `AddChannelOverride(section: ref<MovieSceneSection>, channelName: string, overrideClass: ref<MovieSceneChannelOverrideContainer>)`
  Override the named channel with a new override of OverrideClass, replacing any existing...
- `AddDoubleKey(channel: MovieSceneNumericChannelDescriptor, inTime: FrameNumber, newValue: float, subFrame?: float = 0, timeUnit?: EMovieSceneTimeUnit = "DisplayRate", inInterpolation?: EMovieSceneKeyInterpolation = "SmartAuto")`
  Add a double key and return its identity. InTime is in display-rate frames unless TimeUnit is...
- `AddFloatKey(channel: MovieSceneNumericChannelDescriptor, inTime: FrameNumber, newValue: float, subFrame?: float = 0, timeUnit?: EMovieSceneTimeUnit = "DisplayRate", inInterpolation?: EMovieSceneKeyInterpolation = "SmartAuto")`
  Add a float key and return its identity. InTime is in display-rate frames unless TimeUnit is...
- `AddIntegerKey(section: ref<MovieSceneSection>, channelName: string, frame: int, value: int)`
  Add an integer key to the unique matching integer channel, including an unnamed one. Replaces...
- `AddStringKey(section: ref<MovieSceneSection>, channelName: string, frame: int, value: string)`
  Add a string key to the unique matching string channel, including an unnamed one. Replaces a...
- `ClearSkeletalAnimationMatch(section: ref<MovieSceneSkeletalAnimationSection>)`
  Remove the section's match offsets and reset its match bone
- `EvaluateChannelKeys(section: ref<MovieSceneSection>, channelName: string, startFrame: int, endFrame: int)`
  Sample once per owning-sequence display frame in [StartFrame, EndFrame). Supports float...
- `GetBlendType(section: ref<MovieSceneSection>)`
  Return the section's optional blend type, including whether it is set
- `GetChannelKeys(section: ref<MovieSceneSection>, channelName: string)`
  Snapshot keys as JSON with display frame, subframe, value, index and numeric interpolation...
- `GetChannelKeysByIndex(section: ref<MovieSceneSection>, channelName: string, indices: [int])`
  Snapshot requested key indices in order. Missing indices have null frame and value
- `GetChannelNames(section: ref<MovieSceneSection>)`
  Get all scripting channel names, including NAME_None for unnamed channels
- `GetChannelOverrideClass(section: ref<MovieSceneSection>, channelName: string)`
  Get the class of the named channel's override, or None when the channel is not overridden
- `GetChannelOverrideClasses(section: ref<MovieSceneSection>, channelName: string)`
  List the override classes that can replace the named channel, such as the float or double...
- `GetCompletionMode(section: ref<MovieSceneSection>)`
  Return how the section's animated state is handled after evaluation
- `GetDoubleDefault(channel: MovieSceneNumericChannelDescriptor)`
  Get the double default; use HasDefault to distinguish an absent default
- `GetDoubleKeyValue(channel: MovieSceneNumericChannelDescriptor, key: MovieSceneNumericKeyDescriptor)`
  Read a live double key at double precision
- `GetEndFrame(section: ref<MovieSceneSection>)`
  Get the exclusive end in display-rate frames, rounded down. Raises a script error and returns...
- `GetFloatDefault(channel: MovieSceneNumericChannelDescriptor)`
  Get the float default; use HasDefault to distinguish an absent default
- `GetFloatKeyValue(channel: MovieSceneNumericChannelDescriptor, key: MovieSceneNumericKeyDescriptor)`
  Read a live float key's value
- `GetKeyTime(channel: MovieSceneNumericChannelDescriptor, key: MovieSceneNumericKeyDescriptor, timeUnit?: EMovieSceneTimeUnit = "DisplayRate")`
  Return a live key's time in display-rate frames by default, or in tick-resolution frames
- `GetKeys(channel: MovieSceneNumericChannelDescriptor)`
  Return all keys, including keys outside the section range
