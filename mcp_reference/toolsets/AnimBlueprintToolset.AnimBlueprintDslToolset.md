# AnimBlueprintToolset.AnimBlueprintDslToolset

Graph DSL tools for Animation Blueprint assets: AnimGraphs, state machines, and transition rules.

Call via `call_tool` with `toolset_name="AnimBlueprintToolset.AnimBlueprintDslToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["AnimBlueprintToolset.AnimBlueprintDslToolset.<ToolName>", ...]`, several tools per call.

- `Docs()`
  Returns the common grammar followed by the Animation Blueprint dialect reference. Read it...
- `Edit(assetPath: string, edits: [GraphDslTextReplacement], revision: string, scope?: string = "")`
  Applies ordered exact replacements to the latest session text. Revision must come from the...
- `Read(assetPath: string, scope?: string = "", bIncludePositions?: bool = false)`
  Reads an Animation Blueprint scope as canonical DSL and returns the revision required by Edit...
- `Schema(assetPath: string, nodeType: string)`
  Returns one anim graph node type's schema as a DSL form: its pose inputs and writable...
- `Write(assetPath: string, dsl: string, scope?: string = "")`
  Transactionally applies a DSL document and returns its canonical form and a new revision. A...
