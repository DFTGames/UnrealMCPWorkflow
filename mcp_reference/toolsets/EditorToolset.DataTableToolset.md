# EditorToolset.DataTableToolset

Creates, imports, and edits DataTable assets.

Call via `call_tool` with `toolset_name="EditorToolset.DataTableToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.DataTableToolset.<ToolName>", ...]`, several tools per call.

- `AddRows(dataTable: ref<DataTable>, rowNames: [string])`
  Adds new rows with default values to the data table
- `Create(folderPath: string, assetName: string, schema: ref<ScriptStruct>)`
  Creates a new DataTable asset with the specified column schema
- `Diff(oldAssetPath: string, newAssetPath: string)`
  Returns a human-readable text diff between two DataTable assets
- `GetRows(dataTable: ref<DataTable>, rowNames: [string])`
  Returns the column values for one or more rows as a JSON string
- `GetSchema(dataTable: ref<DataTable>)`
  Returns the column schema of the data table as a JSON string
- `ImportFile(folderPath: string, assetName: string, sourceFile: string, schema: ref<ScriptStruct>, bReplaceExisting?: bool = false, bSave?: bool = false)`
  Imports a file from disk as a DataTable asset. The file's columns must match the property...
- `ListRows(dataTable: ref<DataTable>)`
  Lists the names of all rows in the data table
- `RemoveRows(dataTable: ref<DataTable>, rowNames: [string])`
  Removes rows from the data table
- `RenameRows(dataTable: ref<DataTable>, renames: object)`
  Renames one or more rows in the data table
- `SearchRowStructs(structName?: string = "*")`
  Finds structs that can be used as a DataTable schema
- `SetRows(dataTable: ref<DataTable>, values: string)`
  Sets column values for one or more rows
