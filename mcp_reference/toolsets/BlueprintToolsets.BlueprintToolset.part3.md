# BlueprintToolsets.BlueprintToolset (part 3 of 4)

- `GetVariableReplication(blueprint: ref<Blueprint>, variableName: string)`
  Gets the replication mode of a Blueprint member variable
- `GetVariableTooltip(blueprint: ref<Blueprint>, variableName: string, graph?: ref<EdGraph> = null)`
  Gets the tooltip shown for a Blueprint variable in the editor
- `IsNodeNotePinned(node: ref<EdGraphNode>)`
  Returns whether a node's note bubble is pinned (always visible)
- `ListCommentBoxes(graph: ref<EdGraph>)`
  Lists all comment boxes in a Blueprint graph
- `ListCompatibleEventFunctions(node: ref<K2Node_CreateDelegate>)`
  Lists functions that can be bound to a Create Event node
- `ListComponentEvents(component: ref<ActorComponent>)`
  Lists the bindable delegate events available on a component
- `ListEventDispatchers(blueprint: ref<Blueprint>)`
  Lists all event dispatchers defined on a Blueprint
- `ListEvents(blueprint: ref<Blueprint>)`
  Lists all events visible on the Blueprint - locally defined custom events plus inheritable...
- `ListFunctions(blueprint: ref<Blueprint>)`
  Lists all functions visible on the Blueprint - locally defined plus inheritable ones from the...
- `ListGraphs(blueprint: ref<Blueprint>)`
  Lists all graphs in the Blueprint
- `ListInterfaces(blueprint: ref<Blueprint>, bIncludeInherited?: bool = false)`
  Lists the interfaces implemented by a Blueprint
- `ListVariables(blueprint: ref<Blueprint>, scope?: EBlueprintVariableScope = null, graph?: ref<EdGraph> = null, bIncludeInherited?: bool = false)`
  Lists a Blueprint's variables in one scope, leaving out ones a graph cannot read
- `MoveCategory(blueprint: ref<Blueprint>, category: string, beforeCategory: string)`
  Moves a member category ahead of another in the order the My Blueprint panel lists categories...
- `MoveFunctionParam(graph: ref<EdGraph>, paramName: string, newIndex: int, bInputParam: bool)`
  Moves an input or output of a function to a new position in the function's signature. Calls to...
- `MoveGraph(graph: ref<EdGraph>, beforeGraph: ref<EdGraph>)`
  Moves a function or macro graph just before another of the same kind in the order the My...
- `MoveVariable(blueprint: ref<Blueprint>, variableName: string, newIndex: int)`
  Moves a member variable to another place in the order the My Blueprint panel and the details...
- `MoveVariableToParent(blueprint: ref<Blueprint>, variableName: string)`
  Moves a member variable this Blueprint declares up to its parent Blueprint, as the editor's...
- `RemoveCommentBox(commentBox: ref<EdGraphNode_Comment>)`
  Removes a comment box from its graph
- `RemoveFunctionGraph(blueprint: ref<Blueprint>, graphName: string)`
  Removes a function graph, macro, event graph page or event dispatcher from the Blueprint. The...
- `RemoveFunctionParam(graph: ref<EdGraph>, paramName: string, bInputParam: bool)`
  Removes an input or output from a function or event dispatcher. Output params are not...
- `RemoveInterface(blueprint: ref<Blueprint>, interfaceClass: ref<Object>, bPreserveFunctions?: bool = false)`
  Removes an implemented interface from a Blueprint. The Blueprint must be recompiled afterward
- `RemoveNodePin(node: ref<EdGraphNode>, pin: BlueprintPinID)`
  Removes a specific pin from a node that supports dynamic pin removal
- `RemoveVariable(blueprint: ref<Blueprint>, variableName: string, graph?: ref<EdGraph> = null)`
  Removes a member or local variable from a Blueprint
- `RenameDispatcher(blueprint: ref<Blueprint>, name: string, newName: string)`
  Renames an event dispatcher of a Blueprint. Nodes that call, bind, unbind or clear it, in this...
- `RenameFunctionParam(graph: ref<EdGraph>, paramName: string, newName: string, bInputParam: bool)`
  Renames an input or output of a function. Calls to the function and nodes reading the input...
- `RenameGraph(graph: ref<EdGraph>, newName: string)`
  Renames a function, macro or event graph page of a Blueprint. Nodes that call the function, in...
- `RenameVariable(blueprint: ref<Blueprint>, variableName: string, newName: string, graph?: ref<EdGraph> = null)`
  Renames a member or local variable of a Blueprint. Nodes that read or write the variable...
