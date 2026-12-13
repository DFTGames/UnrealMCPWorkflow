# DataRegistryToolset.DataRegistryTools

Provides tools for querying and inspecting Data Registries.

Call via `call_tool` with `toolset_name="DataRegistryToolset.DataRegistryTools"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["DataRegistryToolset.DataRegistryTools.<ToolName>", ...]`, several tools per call.

- `GetItems(registryName: string, itemNames: [string])`
  Returns cached item data. Items must be loaded in the registry cache to be returned
- `GetRegistryInfo(registryName: string)`
  Returns detailed information about a specific registry
- `GetSchema(registryName: string)`
  Returns the item struct schema as JSON
- `ListDataSources(registryName: string)`
  Returns the editor-defined sources configured on a Data Registry. These are the sources as...
- `ListItems(registryName: string)`
  Returns all item names in a Data Registry
- `ListRegistries(structFilter?: ref<ScriptStruct> = null)`
  Returns the names of all registered Data Registries
- `ListRuntimeSources(registryName: string)`
  Returns the runtime sources for a Data Registry. This is the expanded list including transient...
