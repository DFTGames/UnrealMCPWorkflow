# SlateDebugger.SlateDebuggerSubsystem

Debugs Slate at runtime. The navigation section records focus changes, navigation attempts
(with the hit-test candidates considered) and the input that caused them, so an agent can
explain why a widget received focus. Registered focus-context providers (CommonUI, for one)
add framework state to each focus record. The same recording can be opened in the Navigation
Logger editor tab. Load this when investigating focus or gamepad/keyboard navigation in PIE
or in editor UI. Widget lifetime debugging (constructed, destructed, rebuilt) lives in
UMGDebuggerSubsystem.

Call via `call_tool` with `toolset_name="SlateDebugger.SlateDebuggerSubsystem"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SlateDebugger.SlateDebuggerSubsystem.<ToolName>", ...]`, several tools per call.

- `ClearFocusLog()`
  Clears all recorded events
- `GetCurrentFocus(userIndex?: int = -1)`
  What has focus RIGHT NOW for a user, queried live from Slate, with its full widget path
- `GetFocusEventDetail(seq: int)`
  The full causal chain for ONE event, located precisely by its sequence number (from any...
- `GetFocusEvents(widgetNameFilter: string, eventTypeFilter: string, focusCauseFilter?: string = "", userIndex?: int = -1, maxCount?: int = 50, bIncludePath?: bool = true)`
  Recent events (newest first), filtered
- `GetFocusLogStatus()`
  Recording status: on/off, record count, dropped count, time span
- `GetFocusTimeline(maxCount?: int = 200, eventTypeFilter?: string = "", focusCauseFilter?: string = "", userIndex?: int = -1)`
  Lightweight chronological digest of recorded events (oldest->newest). No paths/callstack
- `ReconstructFocusPath(widgetName: string, occurrenceFromEnd?: int = 0)`
  Reconstructs the causal chain (input -> navigation -> focus + context + callstack) that gave a...
- `StartFocusRecording(bCaptureCallstack?: bool = true, bCaptureContext?: bool = true, bufferSize?: int = 16384)`
  Starts recording Slate focus and navigation events into an in-memory buffer, discarding events...
- `StopFocusRecording()`
  Stops recording. The buffer is retained for querying
