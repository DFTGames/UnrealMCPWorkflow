# CommonUIToolset.CommonUIToolset

AI debugger for CommonUI activation & focus routing in the current PIE session.
Snapshots the activatable tree and input-routing state per local player, diagnoses
why focus is (or isn't) where CommonUI intends it, logs activation/routing events
over time, and provides write tools to test hypotheses (activate/deactivate widgets,
refresh focus, lock the input type). Every tool other than the event-log tools raises
a script error when no PIE session is running.

Call via `call_tool` with `toolset_name="CommonUIToolset.CommonUIToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["CommonUIToolset.CommonUIToolset.<ToolName>", ...]`, several tools per call.

- `ActivateWidget(widgetName: string, localPlayerIndex?: int = -1)`
  Activate a live activatable widget, as if the game had activated it
- `DeactivateWidget(widgetName: string, localPlayerIndex?: int = -1)`
  Deactivate a live activatable widget. Same addressing rules as ActivateWidget, but matches...
- `GetActionBindings(localPlayerIndex?: int = -1)`
  All UI action bindings currently active (reachable by input) for a player
- `GetActivatableTree(localPlayerIndex?: int = -1, bIncludeFullDump?: bool = true)`
  Snapshot of the CommonUI activatable tree: root nodes, action-domain roots with children and...
- `GetEventLoggingStatus()`
  The current status of the logger: on/off, event count, dropped count, time span, subscribed...
- `GetEventTimeline(maxCount?: int = 200, eventTypeFilter?: string = "", localPlayerIndex?: int = -1)`
  Chronological digest of logged events, oldest first. Never carries callstacks; use...
- `GetFocusState(localPlayerIndex?: int = 0)`
  Where Slate focus actually is for a player and where CommonUI intends it to be: the focused...
- `GetInputRoutingState(localPlayerIndex?: int = -1)`
  Everything governing whether input reaches game vs UI for a player: active input mode and...
- `GetLoggedEvents(widgetNameFilter?: string = "", eventTypeFilter?: string = "", localPlayerIndex?: int = -1, maxCount?: int = 50, bIncludeCallstacks?: bool = false)`
  Logged events, filtered
- `RefreshActiveRootFocus(localPlayerIndex?: int = 0)`
  Ask the router to re-apply focus to the active root's desired focus target
- `RemoveInputTypeLock(reason?: string = "CommonUIToolset", localPlayerIndex?: int = 0)`
  Remove an input type lock previously added with SetInputTypeLock
- `SetInputTypeLock(inputType: string, reason?: string = "CommonUIToolset", localPlayerIndex?: int = 0)`
  Lock the effective input type for a player until the lock is removed
- `SetTreeVisualization(bEnabled: bool, bIncludeInactive?: bool = false, bShowLabels?: bool = true, bLeafmostOnly?: bool = false, bShowLegend?: bool = true)`
  Toggle an in-viewport overlay that outlines activatable widgets, color-coded by...
- `StartEventLogging(bCaptureCallstacks?: bool = false, bufferSize?: int = 8192)`
  Begin logging CommonUI events (widget activation/deactivation/rebuild, input mode/config...
- `StopEventLogging()`
  Stop logging; the buffer is retained for querying. Does nothing when not logging
