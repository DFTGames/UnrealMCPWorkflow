# DataflowEditor.DataflowScriptingSubsystem (part 2 of 3)

- `ListNodeTypes(dataflow: ref<Dataflow>, filter: string)`
  Lists the node types that can be added, including the nodes running the sub-graphs and reading...
- `RemoveAllLinks(dataflow: ref<Dataflow>, pinPath: string)`
- `RemoveGraph(dataflow: ref<Dataflow>, graphPath: string)`
  Removes a sub-graph and its nodes
- `RemoveGraphBinding(dataflow: ref<Dataflow>, graphPath: string, bindingName: string)`
  Removes a binding from the signature of a sub-graph, with its pins and links
- `RemoveLink(dataflow: ref<Dataflow>, outputPinPath: string, inputPinPath: string)`
  Remove Link
- `RemoveNodePins(dataflow: ref<Dataflow>, nodePath: string, count: int)`
  Removes the last added pins of a node whose FDataflowNodeInfo::bCanRemovePins is true, with...
- `RemoveNodes(dataflow: ref<Dataflow>, nodePaths: [string])`
  Removes nodes and comments, and their links, as one undo step. Nothing is removed if any path...
- `RemoveVariable(dataflow: ref<Dataflow>, variableName: string)`
  Remove Variable
- `RenameGraph(dataflow: ref<Dataflow>, graphPath: string, newName: string)`
  Renames a sub-graph, and the nodes running it. The main graph has no name
- `RenameGraphBinding(dataflow: ref<Dataflow>, graphPath: string, bindingName: string, newName: string)`
  Renames a binding of the signature of a sub-graph, as its details panel does: its pins keep...
- `RenameNode(dataflow: ref<Dataflow>, nodePath: string, newName: string)`
  Renames a node, as editing its title in the graph editor does. What refers to the node by name...
- `RenameVariable(dataflow: ref<Dataflow>, variableName: string, newName: string)`
  Renames a variable, and updates the nodes reading it
- `SetComment(dataflow: ref<Dataflow>, nodePath: string, comment: string)`
  Set Comment
- `SetCommentStyle(dataflow: ref<Dataflow>, nodePath: string, color: LinearColor, fontSize: int, bShowBubble: bool, bColorBubble: bool, bMovesNodes: bool)`
  Sets how a comment shows, as its details panel does
- `SetDataflowFromTemplate(asset: ref<Object>, templatePath: string)`
  Gives an asset a new embedded Dataflow graph, copied from a template, replacing the graph it...
- `SetDataflowTerminal(asset: ref<Object>, nodeName: string)`
- `SetGraphBindingDataType(dataflow: ref<Dataflow>, graphPath: string, bindingName: string, dataType: string)`
  Changes the type of a binding of the signature of a sub-graph, as its details panel does: the...
- `SetGraphForEach(dataflow: ref<Dataflow>, graphPath: string, bIsForEach: bool)`
- `SetNodePosition(dataflow: ref<Dataflow>, nodePath: string, position: Vector2D)`
- `SetNodeProperties(dataflow: ref<Dataflow>, nodePath: string, properties: object)`
  Sets properties of a node, as listed in FDataflowNodeInfo::Properties, as one undo step. The...
- `SetPinType(dataflow: ref<Dataflow>, pinPath: string, dataType: string)`
  Sets the type of an unlinked output pin of any type, as its "Convert to" menu does (e.g. the...
- `SetPreviewBlueprint(dataflow: ref<Dataflow>, blueprintClass: ref<Object>)`
  Sets the Blueprint actor class the Dataflow editor previews the graph with (e.g. a character...
