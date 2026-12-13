# OptimusScripting.DeformerGraphScriptingSubsystem

Builds, edits, inspects and compiles Deformer Graph assets (UOptimusDeformer).

A deformer contains graphs (UpdateGraph always exists; SetupGraph and trigger graphs are optional),
variables, resources and component bindings. Graphs contain nodes linked through pins.

Graphs, nodes and pins are addressed by path:
- Graph: "UpdateGraph"
- Node:  "UpdateGraph/NodeName", where NodeName is the node's name, not its display name
- Pin:   "UpdateGraph/NodeName.PinName", sub-pins dot-separated, e.g. "UpdateGraph/MyKernel.Primary.Position"

Node types are "<Kind>/<Name>" identifiers from ListNodeTypes, e.g. "DataInterface/OptimusSkinnedMeshDataInterface".

Data domains: "" for a single value (parameter), "Vertex" for one value per vertex, "Vertex.Bone" for several
dimensions, "Vertex x 2" for a multiplier, "'Triangle * 3'" for an expression.

Every change is one undo step. Errors raise, with a message starting with "[Code:Argument]". Assets are not saved.

Every function is both PythonCallable and an MCP tool (AICallable), registered with the toolset registry when it is loaded.

Call via `call_tool` with `toolset_name="OptimusScripting.DeformerGraphScriptingSubsystem"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["OptimusScripting.DeformerGraphScriptingSubsystem.<ToolName>", ...]`, several tools per call.

- `AddComment(deformer: ref<OptimusDeformer>, graphPath: string, comment: string, position: Vector2D, size: Vector2D, color: LinearColor)`
- `AddComponentBinding(deformer: ref<OptimusDeformer>, bindingName: string, componentSource: string)`
  Adds a binding to another component of the actor than the one the deformer is applied to. Link...
- `AddGraph(deformer: ref<OptimusDeformer>, graphType: string, graphName: string)`
- `AddGraphBinding(deformer: ref<OptimusDeformer>, graphPath: string, direction: string, bindingName: string, dataType: string, dataDomain: string)`
  Adds a binding to the signature of a sub-graph: a pin on its entry node (input) or return node...
- `AddKernel(deformer: ref<OptimusDeformer>, graphPath: string, kernelName: string, executionDomain: string, position: Vector2D)`
  Adds a custom compute kernel with no bindings and an empty source
- `AddKernelBinding(deformer: ref<OptimusDeformer>, nodePath: string, direction: string, bindingName: string, dataType: string, dataDomain: string, group?: string = "")`
  Adds a binding and its pin. An input named "Position" gives the source a ReadPosition...
- `AddKernelInputGroup(deformer: ref<OptimusDeformer>, nodePath: string, groupName: string)`
  Adds a secondary input group: inputs read from another component binding than the kernel's...
- `AddLink(deformer: ref<OptimusDeformer>, outputPinPath: string, inputPinPath: string)`
  Links an output pin to an input pin, replacing the input pin's existing link if any
- `AddLinkWithNewPin(deformer: ref<OptimusDeformer>, sourcePinPath: string, targetNodePath: string)`
  Adds a pin to a node that supports it (a kernel adds a binding) with the name, type and data...
- `AddLoopBinding(deformer: ref<OptimusDeformer>, nodePath: string, bindingName: string, dataType: string, dataDomain: string)`
  Adds a value carried through the loop: an input and an output pin on both loop nodes
- `AddNode(deformer: ref<OptimusDeformer>, graphPath: string, nodeType: string, position: Vector2D)`
  Adds a node. Data interface nodes read from the primary component binding unless a component...
- `AddResource(deformer: ref<OptimusDeformer>, resourceName: string, dataType: string, dataDomain: string)`
  Adds a resource: a GPU buffer kernels write and read, kept between frames, accessed with...
- `AddVariable(deformer: ref<OptimusDeformer>, variableName: string, dataType: string, defaultValue: string)`
  Adds a variable, set per deformer instance at runtime and read with "Variable/<Name>" nodes
- `Compile(deformer: ref<OptimusDeformer>)`
  Compiles the graphs and their shaders. Not undoable. Completes once shader compilation has...
- `ConvertSubGraphToFunction(deformer: ref<OptimusDeformer>, nodePath: string, functionName: string, category: string, bIsPublic: bool)`
  Turns a sub-graph into a function graph of the deformer, and the sub-graph node into a node...
- `CreateDeformer(assetPath: string)`
  Creates a deformer asset with an empty UpdateGraph and the primary component binding
- `GetDeformerInfo(deformer: ref<OptimusDeformer>)`
  Returns the compile status, graphs, variables, resources and component bindings of a deformer
