# CheatsToolset.CheatsToolset

Provides tools for listing and running cheat commands on the local player, the same commands you
would type into the console.

Call via `call_tool` with `toolset_name="CheatsToolset.CheatsToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["CheatsToolset.CheatsToolset.<ToolName>", ...]`, several tools per call.

- `CallCheat(cheatName: string, args: string)`
  Runs a cheat on the local player, exactly as if it were typed into the console
- `ListCheats(nameFilter?: string = "")`
  Lists the cheat commands available on the local player
