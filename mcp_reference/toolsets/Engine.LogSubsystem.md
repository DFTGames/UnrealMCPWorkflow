# Engine.LogSubsystem

Provides tools for reading the Unreal Engine output log and controlling
log category verbosity.

Call via `call_tool` with `toolset_name="Engine.LogSubsystem"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["Engine.LogSubsystem.<ToolName>", ...]`, several tools per call.

- `GetLogCategories(filter?: string = "", logFilePath?: string = "")`
  Returns a sorted list of log categories
- `GetLogEntries(logCategory?: string = "", pattern?: string = "", maxEntries?: int = 1000, logFilePath?: string = "", maxCharsPerEntry?: int = 2000)`
  Returns log entries from a log file. Reads the current session's log file by default, but can...
- `GetVerbosity(logCategory: string)`
  Returns the current verbosity level for a log category
- `SetVerbosity(logCategory: string, verbosity: string)`
  Sets the verbosity level for a log category
