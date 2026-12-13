# WidgetFinder.WidgetFinderSubsystem

Locates live Slate widgets with the Widget Finder query grammar, for agents, C++ and Python.
The service is off by default, so call StartService first. Until then nothing is mirrored and queries fail.
This toolset only finds widgets. Pass each result's `Ref` to the SlateInspectorToolset tools to act on it.
Prefer it over the SlateInspectorToolset Snapshot/Observe/Screenshot tools to locate widgets.

Owns the shared query service and the browser panel opened by `WidgetFinder.Open`.
Works in the editor, under -game and in cooked Development, Test and Shipping builds, but needs Slate.

Call via `call_tool` with `toolset_name="WidgetFinder.WidgetFinderSubsystem"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["WidgetFinder.WidgetFinderSubsystem.<ToolName>", ...]`, several tools per call.

- `ClearHighlight()`
  Remove any highlight overlay drawn by Highlight
- `GetQuerySyntax()`
  Retrieve the complete query grammar, so a Query can be built without guessing. Works with the...
- `GetServiceStatus()`
  Read the service state without changing it, to check it is up or that a start stored something
- `Highlight(request: WidgetFinderHighlightRequest)`
  Outline every match in the live UI with the Widget Reflector's debug border, to see what a...
- `Query(request: WidgetFinderQueryRequest)`
  Locate live Slate widgets with a query, whose grammar GetQuerySyntax returns. Needs a running...
- `StartService()`
  Begin mirroring the live Slate widget tree into the store, so Query/Highlight/WaitForQuery can...
- `StopService()`
  Stop mirroring and empty the store, ending the scanning cost. Pending WaitForQuery calls fail...
- `WaitForQuery(request: WidgetFinderWaitRequest)`
  Wait, without polling, until a query's raw match count meets Comparison/Threshold, then return...
