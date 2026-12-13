# EditorToolset.MaterialInstanceToolset

Creates and modifies MaterialInstanceConstant assets.

Call via `call_tool` with `toolset_name="EditorToolset.MaterialInstanceToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.MaterialInstanceToolset.<ToolName>", ...]`, several tools per call.

- `ClearParameters(instance: ref<MaterialInstanceConstant>)`
  Clears all parameter overrides on a material instance, reverting to parent defaults
- `Create(folderPath: string, assetName: string, parent: ref<MaterialInterface>)`
  Creates a new MaterialInstanceConstant asset derived from a parent material...
- `Diff(oldAssetPath: string, newAssetPath: string)`
  Returns a human-readable text diff between two MaterialInstanceConstant assets
- `GetScalarParameter(instance: ref<MaterialInstanceConstant>, name: string)`
  Gets the current value of a scalar parameter on a material instance
- `GetStaticSwitchParameter(instance: ref<MaterialInstanceConstant>, name: string)`
  Gets the value of a static switch parameter on a material instance...
- `GetTextureParameter(instance: ref<MaterialInstanceConstant>, name: string)`
  Gets the texture assigned to a texture parameter on a material instance
- `GetVectorParameter(instance: ref<MaterialInstanceConstant>, name: string)`
  Gets the current value of a vector parameter on a material instance
- `ListParameters(material: ref<MaterialInterface>)`
  Returns all parameters exposed by a material or instance, with their names and types
- `SetParameterOverride(instance: ref<MaterialInstanceConstant>, name: string, bOverride: bool)`
  Enables or disables a parameter override on a material instance...
- `SetParent(instance: ref<MaterialInstanceConstant>, parent: ref<MaterialInterface>)`
  Changes the parent of a material instance
- `SetScalarParameter(instance: ref<MaterialInstanceConstant>, name: string, value: float)`
  Sets the value of a scalar parameter on a material instance
- `SetStaticSwitchParameter(instance: ref<MaterialInstanceConstant>, name: string, value: bool)`
  Sets the value of a static switch parameter on a material instance
- `SetTextureParameter(instance: ref<MaterialInstanceConstant>, name: string, value: ref<Texture>)`
  Assigns a texture to a texture parameter on a material instance
- `SetVectorParameter(instance: ref<MaterialInstanceConstant>, name: string, value: LinearColor)`
  Sets the value of a vector parameter on a material instance
