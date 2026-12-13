# LiveCodingToolset.LiveCodingToolset

Live Coding compile toolset.

Exposes an MCP tool that triggers a Live Coding compile from the running
editor, returning the compile status together with any captured
LogLiveCoding output and UBT compiler diagnostics once the compile
finishes.

Also an editor subsystem that registers itself with UToolsetRegistry for the lifetime of the
editor. Registration can be toggled at runtime via the LiveCodingToolset.Enable CVar.

Call via `call_tool` with `toolset_name="LiveCodingToolset.LiveCodingToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["LiveCodingToolset.LiveCodingToolset.<ToolName>", ...]`, several tools per call.

- `CompileLiveCoding()`
  Triggers a Live Coding compile and returns a pending result that resolves once the compile...
- `EnableLiveCoding()`
  Call before CompileLiveCoding on a session launched with Live Coding off; starts the...
- `IsLiveCodingReady()`
  Poll before calling CompileLiveCoding to avoid blocking on the Broker's initial module load
