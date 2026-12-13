# UMGEditor.UMGDebuggerSubsystem

Debugs UMG at runtime. The widget lifetime log records every user widget constructed,
destructed, rebuilt or invalidated while PIE runs, filterable by name, class, event type
and player, and the same recording can be opened in the Widget Lifetime Log editor tab.
Load this when investigating which widgets are created, rebuilt or torn down in PIE.
Widget Blueprint authoring lives in WidgetBlueprintEditorSubsystem.

Call via `call_tool` with `toolset_name="UMGEditor.UMGDebuggerSubsystem"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["UMGEditor.UMGDebuggerSubsystem.<ToolName>", ...]`, several tools per call.

- `ClearWidgetLifetimeLog()`
  Discards all captured events
- `GetWidgetLifetimeEvents(nameFilter?: string = "", classFilter?: string = "", eventTypeFilter?: string = "", maxCount?: int = 100, playerFilter?: int = -1)`
  Returns captured widget lifetime events, newest first
- `GetWidgetLifetimeLogStatus()`
  Returns whether recording is running plus how many events are held and were dropped
- `ShowWidgetLifetimeLogWindow()`
  Opens or focuses the Widget Lifetime Log editor tab, which shows the same recording. Returns...
- `StartWidgetLifetimeLogging(bufferSize?: int = 16384, bCaptureInvalidations?: bool = false)`
  Starts recording Constructed, Destructed and Rebuilt events for every user widget, discarding...
- `StopWidgetLifetimeLogging()`
  Stops recording. Captured events stay queryable until ClearWidgetLifetimeLog or the next start
