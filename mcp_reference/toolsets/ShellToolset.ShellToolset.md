# ShellToolset.ShellToolset

Runs executable files and noninteractive shell commands, then captures their output.

Call via `call_tool` with `toolset_name="ShellToolset.ShellToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["ShellToolset.ShellToolset.<ToolName>", ...]`, several tools per call.

- `GetWorkingDirectory()`
  Returns the current tool working directory
- `RunProcess(executable: string, arguments: [string], workingDirectory?: string = "", timeoutMilliseconds?: int = 10000)`
  Runs an executable with literal arguments
- `RunShellCommand(command: string, workingDirectory?: string = "", timeoutMilliseconds?: int = 10000)`
  Runs a command through Windows PowerShell
