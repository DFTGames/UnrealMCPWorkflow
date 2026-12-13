# PCGToolset.PCGSpatialToolset

PCGSpatial Toolset

Call via `call_tool` with `toolset_name="PCGToolset.PCGSpatialToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["PCGToolset.PCGSpatialToolset.<ToolName>", ...]`, several tools per call.

- `RunPCGInstantGraph(graph: ref<PCGGraph>, params: object)`
  Runs an instant PCG graph with the specified parameters. Returns an asynchronous result...
