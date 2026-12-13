# AIAssistantEditor.AIAssistantToolset

These functions help the AI assistant inspect its state as it relates to the larger Unreal Editor.

Call via `call_tool` with `toolset_name="AIAssistantEditor.AIAssistantToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["AIAssistantEditor.AIAssistantToolset.<ToolName>", ...]`, several tools per call.

- `GetDockedContext()`
  Returns the UE tab layout and editor context in the window hosting the assistant. Tab...
- `GetProjectContext()`
  Returns important information about the current project and/or current user
