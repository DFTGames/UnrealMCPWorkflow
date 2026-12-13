# TextureGraphToolset.TextureGraphTools

Tools for creating, inspecting, and editing TextureGraph assets.
TextureGraphs are procedural texture authoring graphs.

Call via `call_tool` with `toolset_name="TextureGraphToolset.TextureGraphTools"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["TextureGraphToolset.TextureGraphTools.<ToolName>", ...]`, several tools per call.

- `AddInputParam(graph: ref<TextureGraph>, expressionClass: ref<TG_Expression>, paramName: string, posX?: int = 0, posY?: int = 0)`
  Adds an input-parameter node (a graph-level parameter such as Scalar, Color, or Vector) and...
- `AddNode(graph: ref<TextureGraph>, expressionClass: ref<TG_Expression>, posX?: int = 0, posY?: int = 0)`
  Adds a node of the given expression type to the graph and returns the new node...
- `AddOutput(graph: ref<TextureGraph>, outputName: string, posX?: int = 0, posY?: int = 0)`
  Adds an Output node and returns it. The output is exposed on the graph automatically. If...
- `ConnectPins(graph: ref<TextureGraph>, fromNode: ref<TG_Node>, fromPin: string, toNode: ref<TG_Node>, toPin: string)`
  Connects an output pin on FromNode to an input pin on ToNode
- `CreateTextureGraph(folderPath: string, assetName: string)`
  Creates a new empty TextureGraph asset. This should ONLY be called after getting explicit...
- `DisconnectPins(graph: ref<TextureGraph>, fromNode: ref<TG_Node>, fromPin: string, toNode: ref<TG_Node>, toPin: string)`
  Removes the edge between the specified pins
- `ExportTextureGraph(graph: ref<TextureGraph>, outputFolder: string)`
  Exports every texture output node to a Texture2D asset in the given content folder. Triggers a...
- `GetGraph(graph: ref<TextureGraph>)`
  Returns every node in the graph, each with its input and output pins and, for a connected...
- `GetGraphIssues(graph: ref<TextureGraph>)`
  Validates the graph and returns every issue it reports: the errors and warnings the engine's...
- `ListInputParams(graph: ref<TextureGraph>)`
  Returns the graph's input-parameter nodes: the graph-level parameters such as Scalar, Color...
- `ListNodeTypes()`
  Returns every available TextureGraph expression node type, sorted. A returned class identifies...
- `ListOutputs(graph: ref<TextureGraph>)`
  Returns the graph's Output nodes
- `RemoveInputParam(graph: ref<TextureGraph>, paramName: string)`
  Removes the input-parameter node exposing the named parameter
- `RemoveNode(graph: ref<TextureGraph>, node: ref<TG_Node>)`
  Removes a node and all its connected edges from the graph
- `RemoveOutput(graph: ref<TextureGraph>, outputName: string)`
  Removes the Output node exposing the named output
- `SetNodeAlias(node: ref<TG_Node>, newAlias: string)`
  Renames a node by setting its primary pin's alias name. For Output nodes this additionally...
- `SetOutputSettings(outputNode: ref<TG_Node>, baseName: string, folderPath: string, presetType: ETG_TexturePresetType)`
  Typed shortcut for the most common Output-node configuration. Sets BaseName, FolderPath, and...
- `SetPinValue(node: ref<TG_Node>, pinName: string, value: string)`
  Sets one input pin's value on a node, resolving the pin by argument name or alias. For a...
