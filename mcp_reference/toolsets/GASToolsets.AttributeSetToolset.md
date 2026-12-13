# GASToolsets.AttributeSetToolset

Provides tools for discovering AttributeSet classes and their gameplay attributes.

Call via `call_tool` with `toolset_name="GASToolsets.AttributeSetToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["GASToolsets.AttributeSetToolset.<ToolName>", ...]`, several tools per call.

- `FindAttributeSetClasses()`
  Returns all AttributeSet subclasses found in the project, including their attributes. Covers...
- `ListAttributes(className: string)`
  Returns the gameplay attributes defined on a specific AttributeSet class
