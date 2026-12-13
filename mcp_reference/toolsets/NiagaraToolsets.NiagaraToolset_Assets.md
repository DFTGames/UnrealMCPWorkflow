# NiagaraToolsets.NiagaraToolset_Assets

Niagara Toolset for asset-registry-backed discovery and metadata editing of UNiagaraScript assets.
Read paths use the asset registry only. Write paths load the script and refresh registry tags.

Call via `call_tool` with `toolset_name="NiagaraToolsets.NiagaraToolset_Assets"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["NiagaraToolsets.NiagaraToolset_Assets.<ToolName>", ...]`, several tools per call.

- `FindNiagaraScripts(folderPath: string, name: string, usages: [ENiagaraScriptUsage], visibilities: [ENiagaraScriptLibraryVisibility], supportedUsages: [ENiagaraScriptUsage], bRecursive: bool, bIncludeDeprecated: bool)`
  Searches for UNiagaraScript assets matching the given filters
- `GetAssetDiscoveryInfo()`
  Returns the project's configured asset discovery groups
- `GetNiagaraScriptDigest(objectPath: string)`
  Returns the decoded asset-registry tag metadata for a Niagara script asset
- `SetNiagaraScriptDescription(objectPath: string, newDescription: string, versionTarget: ENiagaraToolsetScriptVersionTarget)`
  Sets the Description field on a Niagara script's FVersionedNiagaraScriptData...
