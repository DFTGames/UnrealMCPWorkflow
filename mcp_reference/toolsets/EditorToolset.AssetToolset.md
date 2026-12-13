# EditorToolset.AssetToolset

Generic, type-agnostic operations on project assets: finding and loading them; managing the
asset and folder lifecycle; inspecting class, tags, metadata, and dependencies; and running
content validation.

Call via `call_tool` with `toolset_name="EditorToolset.AssetToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.AssetToolset.<ToolName>", ...]`, several tools per call.

## Known quirks

- **Assets with no MCP tool** (Paper2D sprites, C++ data assets): see the Known quirks in `editor_toolset.toolsets.python_scripting.PythonScriptingTools`.

## Tools

- `AddUserAssetTags(assetPath: string, tags: [string])`
  Adds the given User Asset Tags to an asset...
- `CreateFolder(path: string)`
  Creates a folder at the specified path
- `Delete(path: string)`
  Deletes an asset or folder
- `Duplicate(path: string, newPath: string)`
  Makes a copy of a folder or asset
- `Exists(path: string)`
  Determines if a folder or asset exists
- `FindAssets(filter?: AssetSearchFilter = {"folderPath": "", "name": "", "assetType": "None", "bRecursive": true, "tags": [], "maxResults": 100})`
  Searches the project for assets that match specific criteria. Only considers assets saved to...
- `FixUpRedirectors(path: string, bDeleteRedirectors?: bool = false)`
  Fixes up object redirectors at or under a path, rewiring the assets that reference them to...
- `GetAssetClass(assetPath: string)`
  Gets the class of an asset
- `GetAssetContentRoots(contains?: string = "", bWritable?: bool = false)`
  Returns the known content-browser roots in the current project
- `GetAssetTags(assetPath: string)`
  Gets the asset registry tags for an asset
- `GetDependencies(assetPath: string)`
  Lists assets that the specified asset depends on
- `GetMetadataTags(assetPath: string)`
  Gets the metadata tags for an asset
- `GetReferencers(assetPath: string)`
  Lists assets that reference the specified asset
- `GetUserAssetTags(assetPath: string)`
  Gets the User Asset Tags on an asset...
- `GetVirtualPaths(paths: [string])`
  Converts internal asset/folder paths to their Content Browser virtual path...
- `IsDirty(assetPath: string)`
  Checks whether an asset has unsaved changes
- `ListFolders(rootPath: string, bRecursive?: bool = true)`
  Lists the folders contained within a folder
- `LoadAsset(assetPath: string)`
  Loads an asset from the project
- `Move(path: string, newPath: string)`
  Moves or renames an asset or folder
- `ReloadAsset(assetPath: string)`
  Reloads an asset from disk, discarding any unsaved in-memory changes
- `RemoveUserAssetTags(assetPath: string, tags: [string])`
  Removes the given User Asset Tags from an asset...
- `SaveAsset(assetPath: string)`
  Saves an asset to disk
- `UpdateMetadataTags(assetPath: string, setTags?: [AssetTagFilter] = null, removeTags?: [string] = null)`
  Sets or removes metadata tags on an asset
- `ValidateAssets(assetPaths: [string])`
  Validates the given assets and returns the errors and warnings found
