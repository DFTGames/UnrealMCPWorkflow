# InputToolset.InputToolset

Presses, holds and releases keys or Enhanced Input actions for the player in a running game (PIE or standalone),
e.g. to move, jump, fire or hold a key that shows a widget. Works for legacy key bindings and Enhanced Input,
without window focus. To click or type in UI widgets, use SlateInspectorToolset instead.

Call via `call_tool` with `toolset_name="InputToolset.InputToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["InputToolset.InputToolset.<ToolName>", ...]`, several tools per call.

- `ApplyInput(request: InputToolsetApplyInputRequest)`
  Presses one or more actions/keys together, holds them for DurationSeconds, then releases them...
- `IsInputApplied(request: InputToolsetIsInputAppliedRequest)`
  Reports whether each entry is currently active. Only Key reads player input
