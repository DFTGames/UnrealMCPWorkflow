# BlueprintToolsets.BlueprintToolset (part 2 of 4)

- `CompileBlueprint(blueprint: ref<Blueprint>, bWarningsAsErrors?: bool = false)`
  Compiles the given Blueprint. Blueprints should be compiled after all graph modifications are...
- `ConnectPins(outputPin: BlueprintPinID, inputPin: BlueprintPinID)`
  Makes a connection between source (output) and dest (input) pins
- `Create(folderPath: string, assetName: string, assetType: ref<Object>)`
  Creates a new Blueprint asset in the project
- `CreateFromActor(folderPath: string, assetName: string, actor: ref<Actor>, bReplaceActor?: bool = false)`
  Creates a new Blueprint asset from an actor placed in a level. The actor's class becomes the...
- `CreateMacroLibrary(folderPath: string, assetName: string, parentClass: ref<Object>)`
  Creates a new Blueprint Macro Library asset in the project
- `CreateNode(graph: ref<EdGraph>, reference: string, pos: IntPoint)`
  Adds the node a reference names to the graph. Entry points such as events are added with...
- `DeleteNode(node: ref<EdGraphNode>)`
  Deletes the node from its graph
- `DiffGraphs(oldGraph: ref<EdGraph>, newGraph: ref<EdGraph>)`
  Compares two versions of a graph with the same matching the editor's Diff window uses
- `DisconnectPins(outputPin: BlueprintPinID, inputPin: BlueprintPinID)`
  Breaks two connected pins
- `FindNodeReferences(graph: ref<EdGraph>, query: string, contextPins?: [BlueprintPinID] = null)`
  Finds the nodes a graph can create whose palette text or reference matches a query
- `FindNodes(graph: ref<EdGraph>, title?: string = "", nodeClass?: ref<Object> = null, bEntryPointsOnly?: bool = false)`
  Finds nodes in a graph by title, class, and/or execution role. All filters are optional and...
- `FindReferencesForPaletteEntry(graph: ref<EdGraph>, menuText: string)`
  Finds the references for a node as it appears in the editor's palette
- `GetClassSettings(blueprint: ref<Blueprint>)`
  Gets the Class Settings of a Blueprint
- `GetCommentBoxText(commentBox: ref<EdGraphNode_Comment>)`
  Returns the text of a comment box
- `GetConnectedSubgraph(node: ref<EdGraphNode>)`
  Returns detailed information for all nodes connected to the given node, including itself
- `GetCreateEventFunction(node: ref<K2Node_CreateDelegate>)`
  Returns the function currently bound to a Create Event node
- `GetDefaultObject(blueprint: ref<Blueprint>)`
  Returns the Class Default Object (CDO) for a Blueprint
- `GetDelegateSignature(node: ref<K2Node_CreateDelegate>)`
  Returns the signature a Create Event node's bound function must implement. Each param is...
- `GetEventReplication(eventNode: ref<EdGraphNode>)`
  Gets where calls to a custom event run
- `GetFunctionFlags(graph: ref<EdGraph>)`
  Returns the detail-panel settings of a Blueprint function
- `GetGraph(blueprint: ref<Blueprint>, graphName: string)`
  Retrieves a specific graph from a Blueprint asset by name
- `GetNodeInfos(nodes: [ref<EdGraphNode>])`
  Retrieves detailed information for a list of Blueprint graph nodes
- `GetNodeNote(node: ref<EdGraphNode>)`
  Returns the note text on a Blueprint node (the small comment bubble shown over an individual...
- `GetNodeTypePins(graph: ref<EdGraph>, reference: string)`
  Returns the pin names and types of the node a reference names, without adding it to the graph
- `GetNodesInCommentBox(commentBox: ref<EdGraphNode_Comment>)`
  Returns the nodes grouped inside a comment box. A box no open editor has touched yet has no...
- `GetParent(blueprint: ref<Blueprint>)`
  Returns the parent class of a Blueprint
- `GetPinValue(pin: BlueprintPinID)`
  Gets the value of a Blueprint graph pin. Must be an input pin that supports default values
- `GetVariableCategory(blueprint: ref<Blueprint>, variableName: string, graph?: ref<EdGraph> = null)`
  Gets the user-defined category of a Blueprint variable. Categories group variables in the My...
- `GetVariableFlags(blueprint: ref<Blueprint>, variableName: string)`
  Gets the detail-panel flags of a Blueprint member variable
- `GetVariableReadOnly(blueprint: ref<Blueprint>, variableName: string)`
  Gets whether a member variable is Blueprint Read Only (graphs can read but not write it)
