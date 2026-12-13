# PerfToolset.GpuProfilerToolset

Per-pass GPU profiler. Captures the GPU work executed in a rendered frame
as a nested tree of render passes, so callers can locate which pass or
material is gating GPU cost.

Call via `call_tool` with `toolset_name="PerfToolset.GpuProfilerToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["PerfToolset.GpuProfilerToolset.<ToolName>", ...]`, several tools per call.

- `TriggerGPUProfile(minInclusiveMs: float)`
  Captures the next rendered frame's GPU work as a nested tree (2-3 frame latency). Top-level...
