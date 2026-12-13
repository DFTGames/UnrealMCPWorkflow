# EditorToolset.CurveTableToolset

Creates, imports, and edits CurveTable assets whose rows are simple (non-rich) curves.

Call via `call_tool` with `toolset_name="EditorToolset.CurveTableToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.CurveTableToolset.<ToolName>", ...]`, several tools per call.

- `AddKey(curveTable: ref<CurveTable>, rowName: string, key: SimpleCurveKey)`
  Adds a key to a row
- `AddRow(curveTable: ref<CurveTable>, rowName: string, defaultValue?: float = null)`
  Adds a new row to the curve table with an optional default value
- `Create(folderPath: string, assetName: string)`
  Creates a new CurveTable asset
- `Diff(oldAssetPath: string, newAssetPath: string)`
  Returns a human-readable text diff between two CurveTable assets
- `GetKeys(curveTable: ref<CurveTable>, rowName: string)`
  Returns all keys for a row
- `ImportFile(folderPath: string, assetName: string, sourceFile: string, interpMode: ERichCurveInterpMode, bReplaceExisting?: bool = false, bSave?: bool = false)`
  Imports a file from disk as a CurveTable asset. The file's first column is the row name;...
- `ListRows(curveTable: ref<CurveTable>)`
  Lists the names of all rows in the curve table
- `RemoveRow(curveTable: ref<CurveTable>, rowName: string)`
  Removes a row from the curve table
- `RenameRow(curveTable: ref<CurveTable>, rowName: string, newRowName: string)`
  Renames a row in the curve table
- `SetKeys(curveTable: ref<CurveTable>, rowName: string, keys: [SimpleCurveKey])`
  Replaces all keys in a row with the provided list
