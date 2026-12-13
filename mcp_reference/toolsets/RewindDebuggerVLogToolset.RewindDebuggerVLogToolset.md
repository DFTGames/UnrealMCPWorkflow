# RewindDebuggerVLogToolset.RewindDebuggerVLogToolset

Rewind Debugger Visual Logger inspection toolset.

Exposes the Visual Logger text lines and shapes recorded in the current Rewind Debugger analysis session to MCP
clients. It needs the Rewind Debugger's Visual Logger integration (the RewindDebuggerVLog module), which is why it is
separate from RewindDebuggerToolset: a build without that integration still has the rest of the Rewind Debugger tools.
The session, object and scrub tools (GetSessionInfo, ListObjects, GetSelectedObject, SetScrubTime, CenterView and the
rest) are in RewindDebuggerToolset.

Typical workflow:
1. RewindDebuggerToolset's GetSessionInfo() to confirm a session is active.
2. RewindDebuggerToolset's GetSelectedObject() or ListObjects() to get the ObjectId of the pawn, controller or other
object to read.
3. ListVisualLogEntries() for its Visual Logger text and shapes; pass the pawn with
bFollowPossessingController = true for bots.
4. RewindDebuggerToolset's SetScrubTime() / CenterView() with a row's "RecordingTime" to surface it in the Rewind
Debugger UI.

Note: ObjectId parameters are typed `int64` because UFUNCTION reflection has no `uint64` binding,
but the underlying gameplay-provider object-id space is `uint64`. Values are bit-cast across the
boundary, so ids above 2^63 will round-trip as negative int64 through the MCP layer. In practice
engine-allocated ids stay well below that range.

Call via `call_tool` with `toolset_name="RewindDebuggerVLogToolset.RewindDebuggerVLogToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["RewindDebuggerVLogToolset.RewindDebuggerVLogToolset.<ToolName>", ...]`, several tools per call.

- `ListVisualLogEntries(objectId: int, startTraceTime: float, endTraceTime: float, categoryFilter: string, bExactCategory: bool, verbosity: string, bFollowPossessingController: bool, limit: int, offset: int)`
  Lists Visual Logger text lines and shapes recorded for ObjectId within [StartTraceTime...
