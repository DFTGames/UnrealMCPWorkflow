# EditorToolset.UserDefinedEnumToolset

Creates and edits user-defined enum assets and the enumerators they contain.

Call via `call_tool` with `toolset_name="EditorToolset.UserDefinedEnumToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.UserDefinedEnumToolset.<ToolName>", ...]`, several tools per call.

- `AddEnumerator(enum: ref<UserDefinedEnum>, displayName: string)`
  Appends a new enumerator to an enum
- `Create(folderPath: string, assetName: string)`
  Creates a new user-defined enum asset with no enumerators
- `GetEnumerators(enum: ref<UserDefinedEnum>)`
  Returns the enumerators of an enum in order
- `IsBitflags(enum: ref<UserDefinedEnum>)`
  Returns whether the enum is marked as a bitflags type
- `MoveEnumerator(enum: ref<UserDefinedEnum>, fromIndex: int, toIndex: int)`
  Moves an enumerator to a new position, shifting the others to accommodate it
- `RemoveEnumerator(enum: ref<UserDefinedEnum>, index: int)`
  Removes the enumerator at the given index, shifting later enumerators down to fill the gap
- `SetBitflags(enum: ref<UserDefinedEnum>, bEnabled: bool)`
  Sets whether the enum is treated as a bitflags type
- `SetDisplayName(enum: ref<UserDefinedEnum>, index: int, displayName: string)`
  Sets the display name of the enumerator at the given index
