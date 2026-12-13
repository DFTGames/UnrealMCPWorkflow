# BlueprintToolsets.BlueprintToolset (part 4 of 4)

- `RetargetNodeClass(node: ref<EdGraphNode>, oldClass: ref<Object>, newClass: ref<Object>)`
  Replaces a node's baked-in class reference from OldClass to NewClass in place, and...
- `SetClassSettings(blueprint: ref<Blueprint>, settings: BlueprintClassSettings)`
  Sets Class Settings of a Blueprint. The Blueprint must be recompiled for the change to take...
- `SetCommentBoxText(commentBox: ref<EdGraphNode_Comment>, text: string)`
  Sets the text on a comment box
- `SetCreateEventFunction(node: ref<K2Node_CreateDelegate>, functionName: string)`
  Binds a function to a Create Event node. Use ListCompatibleEventFunctions to find valid...
- `SetDispatcherSignature(dispatcherGraph: ref<EdGraph>, functionName: string)`
  Replaces an event dispatcher's params with copies of a function's params, as the dispatcher's...
- `SetEventReplication(eventNode: ref<EdGraphNode>, replication: EBlueprintEventReplication, bReliable: bool)`
  Sets where calls to a custom event run. The Blueprint must be recompiled for the change to...
- `SetFunctionFlags(graph: ref<EdGraph>, flags: BlueprintFunctionFlags)`
  Sets detail-panel settings on a Blueprint function. Only the fields set on Flags are applied;...
- `SetFunctionParamType(graph: ref<EdGraph>, paramName: string, paramType: string, bInputParam: bool, options?: BlueprintFunctionParamOptions = {})`
  Changes the type of an input or output of a function, clearing its default value. Connections...
- `SetNodeNote(node: ref<EdGraphNode>, text: string)`
  Sets the note text on a Blueprint node (its comment bubble). The bubble is made immediately...
- `SetNodeNotePinned(node: ref<EdGraphNode>, bPinned: bool)`
  Sets whether a node's note bubble is pinned (always visible), vs. only shown on hover
- `SetNodePosition(node: ref<EdGraphNode>, pos: IntPoint)`
  Sets a new position for the node
- `SetParent(blueprint: ref<Blueprint>, parentClass: ref<Object>)`
  Reparents a Blueprint to a new parent class. The Blueprint must be recompiled afterward
- `SetPinValue(pin: BlueprintPinID, value: string)`
  Sets the value of a Blueprint graph pin. Must be an input pin that supports default values
- `SetVariableCategory(blueprint: ref<Blueprint>, variableName: string, category: string, graph?: ref<EdGraph> = null)`
  Sets the user-defined category on a Blueprint variable. Pass an empty string to reset to the...
- `SetVariableFlags(blueprint: ref<Blueprint>, variableName: string, flags: BlueprintVariableFlags)`
  Sets detail-panel flags of a Blueprint member variable. Every set field is checked against the...
- `SetVariableInstanceEditable(blueprint: ref<Blueprint>, variableName: string, bInstanceEditable: bool)`
  Sets whether a member variable is editable per-instance on actors placed in the level
- `SetVariableReadOnly(blueprint: ref<Blueprint>, variableName: string, bReadOnly: bool)`
  Sets whether a member variable is Blueprint Read Only. A read-only variable can still be read...
- `SetVariableReplication(blueprint: ref<Blueprint>, variableName: string, replication: EBlueprintVariableReplication)`
  Sets the replication mode on a Blueprint member variable. REP_NOTIFY will automatically create...
- `SetVariableTooltip(blueprint: ref<Blueprint>, variableName: string, tooltip: string, graph?: ref<EdGraph> = null)`
  Sets the tooltip shown for a Blueprint variable in the editor
