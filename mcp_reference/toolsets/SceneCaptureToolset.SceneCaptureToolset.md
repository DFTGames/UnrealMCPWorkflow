# SceneCaptureToolset.SceneCaptureToolset

Captures what a world or viewport shows, as video or still images: records the Game/PIE viewport or any editor
viewport to an MP4, takes viewport screenshots, and renders offscreen diagnostic views of a world.

Call via `call_tool` with `toolset_name="SceneCaptureToolset.SceneCaptureToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SceneCaptureToolset.SceneCaptureToolset.<ToolName>", ...]`, several tools per call.

## Known quirks

- **During PIE:** `CaptureGameViewport` with the world from `ListWorlds` (the `UEDPIE_0_...` one) screenshots the running game.
- **Offscreen and editor views:** `Capture` renders offscreen like the game, so editor-only actors are missing from it. `CaptureEditorViewport` with a `captureTransform` returns a screenshot without moving the user's camera.
- **Grey grid:** where a texture should be, it is the placeholder for a texture still loading: capture again.

## Tools

- `Capture(world: ref<World>, camera: SceneCaptureCamera, mode: string, options: SceneCaptureOptions)`
  Renders offscreen from the given world and camera using the specified mode. Use ListModes for...
- `CaptureActiveEditorView(mode: string, options: SceneCaptureOptions)`
  Captures the active editor camera offscreen using the requested mode, without changing the...
- `CaptureEditorViewport(captureTransform?: object = null, annotations?: ViewportAnnotationConfig = null, bShowUI?: bool = false, viewportId?: string = "00000000-0000-0000-0000-000000000000")`
  Redraws and captures an editor viewport with its view and post-process state: a level viewport...
- `CaptureGameViewport(world: ref<World>, maxResolution: int)`
  Captures the current Game or PIE viewport as Slate draws it, with UMG and any other UI over...
- `DescribeMode(mode: string)`
  Describes a mode's purpose, interpretation, limits, registered sub-modes and default. Accepts...
- `GetActiveEditorView(viewportId?: string = "00000000-0000-0000-0000-000000000000")`
  Snapshots a level editor viewport's world, camera and clipping planes: ViewportId's, or the...
- `ListEditorViewports()`
  Lists the open level and asset editor viewports, with ids to pass as Options.ViewportId or to...
- `ListModes(bIncludeUnavailable: bool)`
  Lists canonical names of modes that can capture in this build and session. Aliases are not...
- `ListViewportRecordings()`
  Lists this session's viewport recordings, including the active one
- `ListViews(world: ref<World>)`
  Snapshots actors with active camera components and player camera managers in the given world...
- `ListWorlds()`
  Lists Editor, PIE and Game worlds in the engine's world contexts, including non-renderable...
- `RecordViewport(options: SceneCaptureRecordingOptions, durationSeconds: float)`
  Records a viewport for DurationSeconds, then completes with the finalized file. Canceling the...
- `StartViewportRecording(options: SceneCaptureRecordingOptions)`
  Starts recording a viewport to an MP4 as the user sees it and returns at once;...
- `StopViewportRecording(recordingId: string)`
  Stops a recording and completes once its file is finalized. A recording that already ended...
