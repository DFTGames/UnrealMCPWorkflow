# EditorToolset.DataAssetToolset

Creates and diffs DataAsset assets.

Call via `call_tool` with `toolset_name="EditorToolset.DataAssetToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.DataAssetToolset.<ToolName>", ...]`, several tools per call.

- `Create(folderPath: string, assetName: string, assetType: ref<Object>)`
  Creates a new DataAsset asset in the project
- `Diff(oldAssetPath: string, newAssetPath: string)`
  Returns a human-readable text diff between two DataAsset assets
