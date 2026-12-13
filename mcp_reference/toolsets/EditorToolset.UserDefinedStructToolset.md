# EditorToolset.UserDefinedStructToolset

Creates and edits user-defined struct assets and the variables they contain.

Call via `call_tool` with `toolset_name="EditorToolset.UserDefinedStructToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.UserDefinedStructToolset.<ToolName>", ...]`, several tools per call.

- `AddObjectVariable(struct: ref<UserDefinedStruct>, objectClass: ref<Object>, spec: UserDefinedStructVariableInfo)`
  Adds a UObject-reference variable, applying all fields of Spec atomically
- `AddStructVariable(struct: ref<UserDefinedStruct>, structType: ref<ScriptStruct>, spec: UserDefinedStructVariableInfo)`
  Adds a variable of an arbitrary script-struct type, applying all fields of Spec atomically
- `AddVariable(struct: ref<UserDefinedStruct>, typeName: string, spec: UserDefinedStructVariableInfo)`
  Adds a variable of a primitive or basic struct type, applying all fields of Spec atomically...
- `Create(folderPath: string, assetName: string)`
  Creates a new user-defined struct asset. The new struct starts with one default bool variable...
- `GetTooltip(struct: ref<UserDefinedStruct>)`
  Returns the struct-level developer tooltip
- `ListVariables(struct: ref<UserDefinedStruct>)`
  Returns the variables of a struct in authored order
- `MoveVariable(struct: ref<UserDefinedStruct>, variableName: string, relativeToName: string, bAbove: bool)`
  Moves a variable above or below another variable on the struct
- `RemoveVariable(struct: ref<UserDefinedStruct>, variableName: string)`
  Removes a variable from a struct
- `RenameVariable(struct: ref<UserDefinedStruct>, oldName: string, newName: string)`
  Renames a variable
- `SetTooltip(struct: ref<UserDefinedStruct>, tooltip: string)`
  Sets the struct-level developer tooltip
- `SetVariableDefaultValue(struct: ref<UserDefinedStruct>, variableName: string, defaultValue: string)`
  Sets a variable's default value
- `SetVariableEditableOnInstance(struct: ref<UserDefinedStruct>, variableName: string, bEditableOnInstance: bool)`
  Sets whether a variable is editable on instances of the struct
- `SetVariableSaveGame(struct: ref<UserDefinedStruct>, variableName: string, bSaveGame: bool)`
  Sets whether a variable participates in SaveGame archives
- `SetVariableTooltip(struct: ref<UserDefinedStruct>, variableName: string, tooltip: string)`
  Sets a variable's developer tooltip
