# DataflowAgent.DataflowAgentToolset

Dataflow Agent Toolset - exposes Dataflow graph editing operations as AI agent tools.
The tools call UDataflowScriptingSubsystem, the Dataflow Python API, and return its results as JSON.

Call via `call_tool` with `toolset_name="DataflowAgent.DataflowAgentToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["DataflowAgent.DataflowAgentToolset.<ToolName>", ...]`, several tools per call.

- `AddCommentBox(graph: ref<Dataflow>, nodes: [ref<DataflowEdNode>], comment: string, color?: LinearColor = {"r": 1, "g": 1, "b": 1, "a": 1})`
  Adds a comment box around the given nodes
- `AddNode(graph: ref<Dataflow>, typeName: string, nodeName: string, jsonParams?: string = "", x?: int = 0, y?: int = 0)`
  Adds a node of the given type to the Dataflow graph
- `AddVariable(graph: ref<Dataflow>, name: string, type: string)`
  Adds a new variable to the Dataflow graph...
- `AssignDataflowTemplate(asset: ref<Object>, templateId: string)`
  Assigns a Dataflow template to an existing Dataflow-compatible asset by duplicating the...
- `ConnectNodePins(fromNode: ref<DataflowEdNode>, fromPin: string, toNode: ref<DataflowEdNode>, toPin: string)`
  Connects an output pin of one node to an input pin of another
- `CreateDataflowCompatibleAsset(className: string, name: string, path?: string = "/Game/Dataflow")`
  Creates a new Dataflow-compatible asset (e.g. ChaosClothAsset, GeometryCollection, FleshAsset...
- `CreateDataflowCompatibleAssetFromTemplate(className: string, name: string, path: string, templateId: string)`
  Creates a new Dataflow-compatible asset and initialises its embedded Dataflow graph from a...
- `CreateGraph(name: string, path: string)`
  Creates a new saved Dataflow graph asset
- `DisconnectNodePins(fromNode: ref<DataflowEdNode>, fromPin: string, toNode: ref<DataflowEdNode>, toPin: string)`
  Removes the connection between two node pins
- `ExecuteNodeFunction(node: ref<DataflowEdNode>, functionName: string)`
  Runs a node function, as if its details panel button was pressed. Undoable. On a standalone...
- `GetGraphStructure(graph: ref<Dataflow>)`
  Returns the complete structure of a Dataflow graph including all nodes and connections
- `GetNodeInfo(node: ref<DataflowEdNode>)`
  Returns information about a node as a JSON object (name, type, position, pins)
- `GetNodeTypeSchema(typeName: string)`
  Returns the schema for a Dataflow node type including its input/output pins and editable...
- `ListDataflowCompatibleAssetTypes()`
  Returns a JSON list of every UClass that can host an embedded Dataflow graph (i.e. implements...
- `ListDataflowTemplatesForAssetClass(className: string, bIncludeBlank?: bool = true)`
  Returns a JSON list of Dataflow templates registered for the given asset class. Templates...
- `ListNodeTypes(bCommonOnly?: bool = true)`
  Returns a JSON list of all registered Dataflow node types
- `ListVariables(graph: ref<Dataflow>)`
  Returns all variables defined on the Dataflow graph as a JSON array. Each entry contains...
- `RemoveCommentBox(graph: ref<Dataflow>, commentId: string)`
  Removes a comment box node from the graph
- `RemoveNode(graph: ref<Dataflow>, node: ref<DataflowEdNode>)`
  Removes a node and all its connections from the Dataflow graph
- `RemoveVariable(graph: ref<Dataflow>, name: string)`
  Removes a variable from the Dataflow graph
- `RepositionNode(node: ref<DataflowEdNode>, x: int, y: int)`
  Moves a node to a new position in the graph editor
- `SetVariable(graph: ref<Dataflow>, name: string, value: string)`
  Sets the value of an existing variable using its serialized string representation. The format...
- `UpdateNode(node: ref<DataflowEdNode>, jsonParams: string)`
  Updates an existing node's editable properties via JSON
