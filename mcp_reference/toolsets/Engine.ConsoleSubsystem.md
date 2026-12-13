# Engine.ConsoleSubsystem

Drive engine console operations: read and write console variables (CVars), enumerate exec commands, dispatch exec commands.

Call via `call_tool` with `toolset_name="Engine.ConsoleSubsystem"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["Engine.ConsoleSubsystem.<ToolName>", ...]`, several tools per call.

## Known quirks

- **During PIE:** `RunConsoleCommand` runs in the **editor** world, so a game-mode console command does nothing. Use `execute_python` instead (see `RULES.md` on whether to ask first): `unreal.SystemLibrary.execute_console_command(world, cmd)` with `world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()`.

## Tools

- `GetCVarValue(name: string)`
  Reads the current value of a console variable as its canonical string representation (e.g...
- `RunConsoleCommand(command: string)`
  Executes an arbitrary UE exec command. Output is written to the session log. Python is...
- `SearchCVars(name: string)`
  Finds all console variables that contain a given name
- `SearchConsoleCommands(name: string)`
  Returns exec commands whose name contains the search string (case-insensitive)
- `SetCVarValue(name: string, value: string)`
  Sets the value of a console variable. The value is parsed according to the variable's declared...
