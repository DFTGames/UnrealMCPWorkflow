# PerfToolset.StatsToolset

CPU performance telemetry from Unreal's stats system. Provides high-level
frame timings (game/render/RHI/GPU thread costs), a captured per-scope
timing tree for the latest frame, and per-group counter/memory samples.

Call via `call_tool` with `toolset_name="PerfToolset.StatsToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["PerfToolset.StatsToolset.<ToolName>", ...]`, several tools per call.

- `GetFrameTimings()`
  Reads the engine's per-frame timing globals once (no smoothing - usually the previous frame)
- `GetFrameTree(minInclusiveMs: float, maxDepth: int, pathFilter: string)`
  Captures the latest stat frame as a nested tree. Siblings sorted most-expensive first...
- `GetStatCounters(groupName: string, bIncludeZero: bool)`
  Samples every non-cycle counter in a stat group for a single frame: integer/float counters and...
- `ListStatGroups()`
  Enumerates registered stat groups. Names are STATGROUP_-prefixed and match the argument...
