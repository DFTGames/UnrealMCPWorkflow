# MediaToolset.MediaToolset

Reads images and samples video files. Paths resolve through FileSystemToolset, so native, Unreal virtual-content and plugin paths are all accepted.

Call via `call_tool` with `toolset_name="MediaToolset.MediaToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["MediaToolset.MediaToolset.<ToolName>", ...]`, several tools per call.

- `GetVideoInfo(path: string)`
  Reads container metadata. Windows Media Foundation is required
- `ReadImageFile(path: string)`
  Reads up to 64 MiB of encoded PNG, JPEG, GIF, BMP, or WebP data without re-encoding
- `SampleFrames(path: string, startSeconds: float, endSeconds: float, maxFrames?: int = 8, maxEdge?: int = 1024)`
  Samples midpoint-spaced frames in a time range. Windows only
- `SkimVideo(path: string, maxFrames?: int = 12, maxEdge?: int = 512)`
  Samples midpoint-spaced frames over the video's known duration. Windows only
