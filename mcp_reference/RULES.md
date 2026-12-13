# Unreal MCP usage rules

## Finding tools (do this first)

This project contains a generated tool reference at `mcp_reference/`.

1. Read `mcp_reference/INDEX.md` to find the toolset you need.
2. Read `mcp_reference/toolsets/<full toolset name>.md` for its exact tool names
   and signatures. If a toolset is split, the files end `.part1.md`,
   `.part2.md` and so on; read all parts you need.
3. If a parameter's type is a capitalised name outside `ref<...>`, look it up
   in `mcp_reference/ENUMS.md`. If it is listed (such as `EMaterialProperty`), it
   is an enum: its values are in `ENUMS.md` itself or, when that file is
   split, in the `mcp_reference/ENUMS.part<N>.md` file it lists the enum under. If
   it is not listed, it is a struct.
4. The files are deliberately compact. Before calling, fetch the live schema
   with `describe_tools` for any tool that has:
   - a struct or untyped parameter (a capitalised type not in `ENUMS.md`, or
     `object`, `[object]` or `any`);
   - a one-line description ending in `...` (the rest was cut);
   - a `string` parameter whose format the description does not give (a
     path, JSON and so on).

   Put every such tool into ONE call, by full name:
   `tool_names=["EditorToolset.LevelToolset.TraceWorld",
   "EditorToolset.ObjectToolset.SetProperties"]`.
5. Call the tool through `call_tool` with `toolset_name` set to the FULL
   toolset name and `tool_name` set to the short tool name (for example
   `toolset_name="EditorToolset.AssetToolset"`, `tool_name="SaveAsset"`).

**Do not call `describe_toolsets` or `list_toolsets`; use the files above.**
Their responses are large enough to be cut or rejected by some clients, and
`INDEX.md` already lists every toolset. There is no `describe_toolset`
(singular) on UE 5.9.

Call `ToolsetRegistry.AgentSkillToolset` `ListSkills` when you start work
in the editor. For any skill that fits the task, read it with `GetSkills`
and follow it.

## Reading signatures

Signatures look like this:

```
AddExpression(materialOrFunction: ref<Object>, expressionClass: ref<Object>, x?: int = 0, y?: int = 0)
```

- `?` marks an optional parameter; `= 0` shows its default.
- `ref<X>` means pass `{"refPath": "/Game/Path/Asset.Asset"}`.
- `[X]` means an array of X; for example `[string]` is an array of strings.
- A capitalised type outside `ref<...>` is an enum or a struct; see steps 3
  and 4.
- If a call still fails on a parameter, read the error before retrying: it
  names the valid parameters or the type it expected. Use `describe_tools`
  for the full schema rather than guessing.

## If you get stuck

- If you cannot find a tool for the task, STOP and tell the user what you were
  looking for. Do not guess tool names.
- Never probe for tool names by calling ones you have not confirmed exist.
- Never search the web, scan the filesystem, enumerate processes, or read
  Unreal log files to work out the API.
- Never call the MCP server through PowerShell, curl, or any HTTP client. Use
  the MCP tools directly.
- Never create helper scripts or request/response files in the project root.

## Working efficiently

- Batch independent operations into parallel tool calls.
- There is no `ProgrammaticToolset` or `execute_tool_script` on UE 5.9. The
  only way to chain many tool calls in one request is `execute_python`
  (`toolset_name="editor_toolset.toolsets.python_scripting.PythonScriptingTools"`),
  which runs **unsandboxed** Python with full editor access and can call
  `call_tool` from the script.
  This project approved `execute_python` for chaining multi-step work
  without asking each time: prefer one script to many separate calls.
  Call the PythonScriptingTools `read_me` tool once per conversation
  before the first `execute_python`.
- Verify once at the end of a task, not after every change.

## Known quirks

Quirks that belong to one toolset are in that toolset's file, under "Known
quirks" (for a split toolset, in its unsuffixed file); "(5.8)" marks one
recorded on UE 5.8 and not yet re-confirmed on 5.9. The general ones:

- **Slow tasks refuse calls.** While the editor runs a slow task (texture
  import, shader compile, package save), a call returns `Not run: the Unreal
  Editor is running a slow task...` and changes nothing; retry it.
- **Asset folders:** create assets in a sensible folder such as
  `/Game/Materials`, not `/Game` root.
- **Assets with no MCP tool** (Paper2D sprites, C++ data assets): see the
  Known quirks in
  `editor_toolset.toolsets.python_scripting.PythonScriptingTools`.
