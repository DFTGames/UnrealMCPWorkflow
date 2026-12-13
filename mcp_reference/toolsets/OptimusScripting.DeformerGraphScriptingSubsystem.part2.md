# OptimusScripting.DeformerGraphScriptingSubsystem (part 2 of 3)

- `GetGraphInfo(deformer: ref<OptimusDeformer>, graphPath: string)`
  Graphs
- `GetKernelInfo(deformer: ref<OptimusDeformer>, nodePath: string)`
  Kernels
- `GetLoopInfo(deformer: ref<OptimusDeformer>, nodePath: string)`
- `GetNodeInfo(deformer: ref<OptimusDeformer>, nodePath: string)`
  Nodes
- `ListComponentSources()`
  List Component Sources
- `ListDataTypes()`
  List Data Types
- `ListNodeTypes(deformer: ref<OptimusDeformer>, filter: string)`
  Lists the node types that can be added to the deformer's graphs, including nodes reading its...
- `RemoveAllLinks(deformer: ref<OptimusDeformer>, pinPath: string)`
- `RemoveComponentBinding(deformer: ref<OptimusDeformer>, bindingName: string)`
  Removes a binding and every node reading it. The primary binding cannot be removed
- `RemoveGraph(deformer: ref<OptimusDeformer>, graphPath: string)`
  Removes a graph and its nodes. The update graph cannot be removed
- `RemoveGraphBinding(deformer: ref<OptimusDeformer>, graphPath: string, bindingName: string)`
  Removes a binding from the signature of a sub-graph, with its pins and links
- `RemoveKernelBinding(deformer: ref<OptimusDeformer>, nodePath: string, bindingName: string)`
  Removes a binding, with its pin and links
- `RemoveKernelInputGroup(deformer: ref<OptimusDeformer>, nodePath: string, groupName: string)`
  Removes a secondary input group, with its bindings, pins and links
- `RemoveLink(deformer: ref<OptimusDeformer>, outputPinPath: string, inputPinPath: string)`
  Remove Link
- `RemoveLoopBinding(deformer: ref<OptimusDeformer>, nodePath: string, bindingName: string)`
  Remove Loop Binding
- `RemoveNodes(deformer: ref<OptimusDeformer>, nodePaths: [string])`
  Removes nodes and their links, as one undo step. Nothing is removed if any path is invalid
- `RemoveResource(deformer: ref<OptimusDeformer>, resourceName: string)`
  Removes a resource and every node accessing it
- `RemoveVariable(deformer: ref<OptimusDeformer>, variableName: string)`
  Removes a variable and every node reading it
- `RenameBinding(deformer: ref<OptimusDeformer>, pinPath: string, newName: string)`
  Renames a binding and its pins. Links are kept
- `RenameComponentBinding(deformer: ref<OptimusDeformer>, bindingName: string, newName: string)`
  The primary binding keeps its name
- `RenameGraph(deformer: ref<OptimusDeformer>, graphPath: string, newName: string)`
  Renames a trigger graph, function graph or sub-graph. The setup and update graphs keep their...
- `RenameKernelInputGroup(deformer: ref<OptimusDeformer>, nodePath: string, groupName: string, newName: string)`
  Renames a secondary input group, which is also the HLSL namespace of its bindings. Links are...
- `RenameResource(deformer: ref<OptimusDeformer>, resourceName: string, newName: string)`
- `RenameVariable(deformer: ref<OptimusDeformer>, variableName: string, newName: string)`
- `SetBindingDataDomain(deformer: ref<OptimusDeformer>, pinPath: string, dataDomain: string)`
  Sets the data domain of a binding and its pins, which removes the links the new data domain is...
