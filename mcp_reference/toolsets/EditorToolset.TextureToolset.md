# EditorToolset.TextureToolset

Imports image files as Texture2D assets, reads texture dimensions and pixel data, and exports
Texture2D assets to PNG files on disk.

Call via `call_tool` with `toolset_name="EditorToolset.TextureToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.TextureToolset.<ToolName>", ...]`, several tools per call.

## Known quirks

- **Imports:** each `ImportFile` is a slow task, so in a parallel batch of imports about half are refused: re-send only those.
- **Texture settings:** see the Known quirks in `EditorToolset.ObjectToolset`.

## Tools

- `ExportPng(texture: ref<Texture2D>, filePath: string)`
  Exports a Texture to a PNG file on disk
- `GetSize(texture: ref<Texture2D>)`
  Returns the dimensions of a Texture2D in pixels
- `ImportFile(folderPath: string, assetName: string, sourceFile: string, bReplaceExisting?: bool = false, bSave?: bool = false)`
  Imports an image file from disk as a Texture2D asset
- `ReadTexture(texture: ref<Texture2D>)`
  Reads a Texture and returns it as an image
