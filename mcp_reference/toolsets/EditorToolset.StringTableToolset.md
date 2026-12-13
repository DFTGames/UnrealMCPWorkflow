# EditorToolset.StringTableToolset

Creates, imports, and edits StringTable assets.

Call via `call_tool` with `toolset_name="EditorToolset.StringTableToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.StringTableToolset.<ToolName>", ...]`, several tools per call.

- `Create(folderPath: string, assetName: string)`
  Creates a new StringTable asset
- `Diff(oldAssetPath: string, newAssetPath: string)`
  Returns a human-readable text diff between two StringTable assets
- `GetEntry(stringTable: ref<StringTable>, key: string)`
  Returns the source string for a specific key
- `GetNamespace(stringTable: ref<StringTable>)`
  Returns the namespace of a StringTable asset
- `GetTableId(stringTable: ref<StringTable>)`
  Returns the table ID for a StringTable asset. The table ID is derived from the asset's package...
- `ImportFile(folderPath: string, assetName: string, sourceFile: string, bReplaceExisting?: bool = false, bSave?: bool = false)`
  Imports a file from disk as a StringTable asset. The file must have a header row with at least...
- `ListKeys(stringTable: ref<StringTable>)`
  Lists all keys in the string table
- `RemoveEntry(stringTable: ref<StringTable>, key: string)`
  Removes an entry from the string table
- `SetEntry(stringTable: ref<StringTable>, key: string, value: string)`
  Adds or updates an entry in the string table. If the key already exists its value is replaced;...
