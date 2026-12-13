# NiagaraToolsets.NiagaraToolset_Info

Niagara Toolset for general Niagara information and guidance.

Provides:
- Enum value lookups
- General usage information

Call these functions when you need context about Niagara types.

Call via `call_tool` with `toolset_name="NiagaraToolsets.NiagaraToolset_Info"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["NiagaraToolsets.NiagaraToolset_Info.<ToolName>", ...]`, several tools per call.

- `UEnum_Info(enum: ref<Enum>)`
  Returns information about a UEnum and all its values. ALWAYS call this when working with a...
