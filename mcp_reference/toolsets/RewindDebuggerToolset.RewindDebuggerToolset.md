# RewindDebuggerToolset.RewindDebuggerToolset

Rewind Debugger recording inspection toolset.

Exposes recorded session data — objects, events, property snapshots, and decoded trace events
from typed trace producers — to MCP clients, plus navigation entry points to drive the editor
UI to a specific recorded object and moment in time. Requires an active Rewind Debugger
analysis session (either a live PIE recording or a loaded trace file). Call GetSessionInfo
first to confirm a session is active before querying object data.

Typical workflow:
0. OpenTraceFile(path) to load a saved recording; poll GetSessionInfo until AnalysisComplete.
1. GetSessionInfo() to confirm a session is active and get the time range.
2. GetSelectedObject() to check whether the user already has an object focused in the
outliner. If not, call ListObjects() to find objects by class name and get their ObjectIds.
3. GetObjectEvents() / ListObjectTraceEvents() to see what events fired on an object
in a time range. GetObjectEvents reads the generic gameplay-event channel;
ListObjectTraceEvents aggregates typed trace producers that register an
IRewindDebuggerToolsetEventDecoder (e.g. ChatCompletion).
4. GetObjectProperties() to inspect property state at a specific moment, or
GetTraceEventDetails() to decode a specific typed event in full.
5. SelectObject() / SetScrubTime() to surface a particular object and moment
in the Rewind Debugger UI when reporting findings back to the user.
RewindDebuggerVLogToolset's ListVisualLogEntries() for Visual Logger text and shapes; pass the pawn with
bFollowPossessingController = true for bots.

Note: ObjectId parameters are typed `int64` because UFUNCTION reflection has no `uint64` binding,
but the underlying gameplay-provider object-id space is `uint64`. Values are bit-cast across the
boundary, so ids above 2^63 will round-trip as negative int64 through the MCP layer. In practice
engine-allocated ids stay well below that range.

Call via `call_tool` with `toolset_name="RewindDebuggerToolset.RewindDebuggerToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["RewindDebuggerToolset.RewindDebuggerToolset.<ToolName>", ...]`, several tools per call.

- `CenterView(time: float)`
  Re-centres the Rewind Debugger visible view range on Time, preserving the current view width...
- `CloseTrace()`
  Closes the current analysis session and clears the Rewind Debugger's tracks, freeing its...
- `GetObjectEvents(objectId: int, startTime: float, endTime: float)`
  Returns all events that fired on a recorded object within a time range. Events represent...
- `GetObjectProperties(objectId: int, time: float)`
  Returns the recorded property state of an object at or before a given time. Uses...
- `GetSelectedObject()`
  Returns the object currently selected in the Rewind Debugger outliner, if any
- `GetSessionInfo()`
  Returns the current Rewind Debugger session state. Call this first to confirm a session is...
- `GetTraceEventDetails(source: string, eventId: string)`
  Returns the full decoded JSON for a single trace event from a named source
- `ListObjectTraceEvents(objectId: int, startTime: float, endTime: float, sourceFilter: string, includedNameFilter: string, excludedNameFilter: string, limit: int, offset: int)`
  Lists trace events attributed to ObjectId within [StartTime, EndTime], aggregated across every...
- `ListObjects(className?: string = "")`
  Lists all objects recorded in the current session, optionally filtered by class name. Each...
- `OpenTraceFile(filePath: string)`
  Opens a saved Rewind Debugger recording (.utrace) by absolute path as the editor's analysis...
- `SelectObject(objectId: int)`
  Selects a recorded object in the Rewind Debugger panel and opens the details panel so its...
- `SetScrubTime(time: float)`
  Moves the Rewind Debugger scrub cursor to a specific recording time. The engine clamps to the...
