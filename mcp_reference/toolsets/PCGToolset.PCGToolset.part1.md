# PCGToolset.PCGToolset

Toolset for building and modifying PCG graphs

Call via `call_tool` with `toolset_name="PCGToolset.PCGToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["PCGToolset.PCGToolset.<ToolName>", ...]`, several tools per call.

- `AddCommentBox(graph: ref<PCGGraph>, nodes: [ref<PCGNode>], comment: string, color?: LinearColor = {"r": 1, "g": 1, "b": 1, "a": 1})`
  Adds a comment box around the given nodes. Note: If the bounding box of the nodes include...
- `AddNode(graph: ref<PCGGraph>, nativeNodeType: string, nodeName: string, jsonParams?: string = "", nodeTitle?: string = "", nodeComment?: string = "", xPositionIdx?: int = 0, yPositionIdx?: int = 0)`
  Adds a native node to the graph
- `AddSubgraphNode(graph: ref<PCGGraph>, subGraphForNode: ref<PCGGraph>, nodeName: string, jsonParams?: string = "", nodeTitle?: string = "", nodeComment?: string = "", xPositionIdx?: int = 0, yPositionIdx?: int = 0)`
  Adds a subgraph node to the graph
- `ConnectNodePins(fromNode: ref<PCGNode>, fromPinLabel: string, toNode: ref<PCGNode>, toPinLabel: string)`
  Add an edge between two nodes connected to the specified pins
- `CreateGraph(name: string, path?: string = "/Game/PCG")`
  Creates a new saved PCG graph asset
- `DisconnectNodePins(fromNode: ref<PCGNode>, fromPinLabel: string, toNode: ref<PCGNode>, toPinLabel: string)`
  Removes the edge between two nodes connected to the specified pins
- `DrawSpline(actorLabel: string, actorTag: string, bRedraw: bool, bClosedSpline: bool)`
  Triggers the user to draw a spline in the viewport to be used later in the world building...
- `ExecuteGraphInstance(executionSource: ref<Object>)`
  Schedules generation. Allow editor ticks until the returned result is complete, then inspect...
- `GetExecutionSources(executionSource?: ref<Object> = null)`
  Returns registered execution sources as JSON entries with executionSource, gridSize and...
- `GetGraphDescription(graph: ref<PCGGraph>)`
  Returns the description of a PCG graph
- `GetGraphInstanceParams(pCGVolume: ref<PCGVolume>)`
  Gets the graph instance params of a specific actor, actor MUST have a graph instance
- `GetGraphSchema(graph: ref<PCGGraph>)`
  Returns the schema for a PCG Graph's graph parameters
- `GetGraphStructure(graph: ref<PCGGraph>)`
  Returns the complete structure of a PCG graph including all nodes, connections, exposed...
- `GetNativeNodeSchema(nodeName: string)`
  Returns the schema for a PCG node type including input/output pins, parameters, and their...
- `GetNodeDataView(executionSource: ref<Object>, node: ref<PCGNode>, pinLabel?: string = "Out", attributeName?: string = "", startIndex?: int = 0, endIndex?: int = -1, executionStack?: string = "")`
  Returns a JSON Data View of a specific node's output data from the supplied execution source...
- `GetNodeInfo(node: ref<PCGNode>)`
  Returns node details including name, position, and all parameter values
- `ListAvailableSubgraphs()`
  Lists the PCG graphs that can be used with the Subgraph native node. Only these graphs should...
- `ListGraphInstances()`
  Gets all actors with a PCG graph instance in the scene
- `ListNativeNodes()`
  Returns a list of available native PCG node type names
- `RemoveCommentBox(graph: ref<PCGGraph>, commentId: string)`
  Removes a comment box from the graph. Does not affect the nodes it contains
- `RemoveGraphParams(graph: ref<PCGGraph>, paramNames: [string])`
  Removes graph parameters to a specific PCG graph, such that they are not overridable anymore
- `RemoveNode(graph: ref<PCGGraph>, node: ref<PCGNode>)`
  Removes the node from the graph, will also remove edges connected to the node
- `RepositionNode(node: ref<PCGNode>, xPositionIdx: int, yPositionIdx: int)`
  Change the position of node
- `ResetGraphInstanceParams(pCGVolume: ref<PCGVolume>, paramNames: [string])`
  Resets the given graph instance params back to the graph's default values. Actor MUST have a...
- `SetGraphDescription(graph: ref<PCGGraph>, description: string)`
  Set the description of a PCGGraph
- `SetGraphInstanceParams(pCGVolume: ref<PCGVolume>, jsonParams: string)`
  Sets the graph instance params of a specific actor, actor MUST have a graph instance
- `SetGraphParams(graph: ref<PCGGraph>, params: [PCGParamDefinition])`
  Adds one or more graph user parameters to a specific PCG graph, such that they will be...
- `SetNodeComment(node: ref<PCGNode>, nodeComment: string)`
  Change the comment on the specified node
