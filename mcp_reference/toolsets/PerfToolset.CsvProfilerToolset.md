# PerfToolset.CsvProfilerToolset

Reads CSV profiler captures (text .csv or compressed .csv.bin) named by a virtual content path, and
reduces them to bounded summaries: stat and event names, per-stat aggregates over a frame range, a
per-frame value window, and the event list. Raw capture bytes are never returned, so large captures
can be inspected without their contents entering model context.

Call via `call_tool` with `toolset_name="PerfToolset.CsvProfilerToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["PerfToolset.CsvProfilerToolset.<ToolName>", ...]`, several tools per call.

- `GetCsvInfo(path: string, statNameFilter?: string = "", bIncludeAllMetadata?: bool = false, groupDepth?: int = 8)`
  Surveys a capture without returning per-frame values. StatGroups (the group histogram) is...
- `ListEvents(path: string, count?: int = 256, frameStart?: int = 0, frameEnd?: int = -1)`
  Returns the capture's events with their frame indices. Repeats of the same event name on one...
- `ReadStatValues(path: string, statName: string, frameStart?: int = 0, count?: int = 256)`
  Returns up to Count per-frame values of one stat, starting at FrameStart. An over-large Count...
- `ReduceStat(path: string, statNames: [string], frameStart?: int = 0, frameEnd?: int = -1)`
  Reduces each requested stat to average, min, max, total, and the P50/P90/P95/P99 percentiles...
- `TopStats(path: string, count?: int = 10, rankBy?: ECsvProfilerStatRanking = "Average", statNameFilter?: string = "", frameStart?: int = 0, frameEnd?: int = -1)`
  Ranks the capture's stats by a reduced aggregate (average, max, total, or a P50/P90/P95/P99...
