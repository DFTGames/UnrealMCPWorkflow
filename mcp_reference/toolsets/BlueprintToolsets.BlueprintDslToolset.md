# BlueprintToolsets.BlueprintDslToolset

Graph DSL tools for Blueprint assets, including Level Blueprints, whose path is
"<MapPath>.<MapName>:PersistentLevel.<MapName>".

Call via `call_tool` with `toolset_name="BlueprintToolsets.BlueprintDslToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["BlueprintToolsets.BlueprintDslToolset.<ToolName>", ...]`, several tools per call.

- `Diff(oldAssetPath: string, newAssetPath: string)`
  Returns a line diff of two Blueprints: their graphs as DSL, their collapsed nodes' outputs as...
- `Docs()`
  Returns the common grammar followed by the Blueprint dialect reference. Read it before the...
- `Edit(assetPath: string, edits: [GraphDslTextReplacement], revision: string, scope?: string = "")`
  Applies ordered exact replacements to the latest session text. Revision must come from the...
- `FindNodeReferences(assetPath: string, query: string)`
  Returns Graph DSL node references whose palette name, category or reference contains the query...
- `Read(assetPath: string, scope?: string = "", bIncludePositions?: bool = false)`
  Reads a Blueprint scope as canonical DSL and returns the revision required by Edit...
- `Schema(assetPath: string, nodeType: string)`
  Returns one node type's schema as a DSL form. Query unfamiliar node types before writing:...
- `Write(assetPath: string, dsl: string, scope?: string = "")`
  Transactionally applies a DSL document and returns its canonical form and a new revision. A...
