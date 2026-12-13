# PerfToolset.MemoryToolset

Memory use of the process this toolset runs in, as the platform reports it. In UEFN that is the editor itself, not the island
or its play session: use ValkyrieFortniteToolset.MemoryCalculationToolset for an island's memory, and
InsightsToolset.MemorySnapshotToolset for a running client.

Call via `call_tool` with `toolset_name="PerfToolset.MemoryToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["PerfToolset.MemoryToolset.<ToolName>", ...]`, several tools per call.

- `GetProcessMemory()`
  Returns the current and peak memory use of the process this toolset runs in; in UEFN, the...
