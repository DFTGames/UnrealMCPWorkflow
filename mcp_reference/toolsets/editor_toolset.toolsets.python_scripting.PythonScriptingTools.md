# editor_toolset.toolsets.python_scripting.PythonScriptingTools

Executes arbitrary, unsandboxed Python in the editor with full access to the
`unreal` module, and looks up that module's API.

Use this to call tools from a script with call_tool, chaining dependent calls and
reducing large results before they return, and to reach the unreal API where no
tool exposes the needed functionality or option, or when the user asks for a
custom Python script.

Call via `call_tool` with `toolset_name="editor_toolset.toolsets.python_scripting.PythonScriptingTools"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["editor_toolset.toolsets.python_scripting.PythonScriptingTools.<ToolName>", ...]`, several tools per call.

## Known quirks

- **Paper2D sprites:** no MCP tool creates them. Create with `AssetTools.create_asset(name, folder, unreal.PaperSprite, unreal.PaperSpriteFactory())` (the factory's starting texture is not exposed), then `set_editor_property` `source_uv`, `source_dimension` and `source_texture`; each set rebuilds the sprite's render data. To tint a placed sprite use `set_editor_property('sprite_color', ...)`: `set_sprite_color` did not stick in the editor.
- **C++ data assets:** `create_asset(name, folder, unreal.MyDataAsset, None)` picks the data-asset factory itself. Struct fields that are `BlueprintReadOnly` cannot be assigned as Python attributes; use `struct.set_editor_property(...)`.

## Tools

- `execute_python(script: CodeBlock)`
  Runs a Python script in the editor's interpreter on the game thread...
- `get_symbol(name: string)`
  Returns the documentation of a registered tool, or of a type, function, method, or property in...
- `read_me()`
  Usage instructions for execute_python. Call this once per conversation before using...
- `search_symbols(pattern?: string = "", max_results?: int = 100, match?: ApiSymbolMatch = "SIGNATURE", kinds?: [ApiSymbolKind] = null, accepts?: string = "", returns?: string = "")`
  Searches the registered tools and the `unreal` Python API for types, functions, methods, and...
