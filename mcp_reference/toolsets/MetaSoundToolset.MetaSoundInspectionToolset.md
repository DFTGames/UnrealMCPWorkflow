# MetaSoundToolset.MetaSoundInspectionToolset

What is on a MetaSound builder right now. Read-only.

Topology, node ids, variables and graph-input defaults are per page. Tools reading them take a
Page, empty for the targeted one; reads never move the builder. Graph outputs and interfaces are
document-wide.

Call via `call_tool` with `toolset_name="MetaSoundToolset.MetaSoundInspectionToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["MetaSoundToolset.MetaSoundInspectionToolset.<ToolName>", ...]`, several tools per call.

- `DescribeGraph(builderName: string, page?: string = "")`
  The whole document in one call: interfaces, graph I/O with defaults, variables, nodes with...
- `DescribeNode(builderName: string, node: string, page?: string = "")`
  One node with its pins and the values authored onto them -- the record a document read...
- `DiffPages(builderName: string, pageA: string, pageB: string)`
  Compares two pages across topology and paged input defaults. Every array empty means they...
- `FindAllConnections(builderName: string, page?: string = "")`
  Every edge on Page, addressed by node ref. Edges whose pin names do not resolve against the...
- `FindAllNodes(builderName: string, page?: string = "")`
  Every node on Page, interface and graph-I/O nodes included...
- `FindBuilderInterfaces(builderName: string)`
  Interfaces declared on this builder
- `FindGraphInputDefaults(builderName: string, page?: string = "")`
  Graph-input defaults on Page. Inputs with no default there are omitted
- `FindGraphInputs(builderName: string, page?: string = "")`
  Graph inputs as Name / DataType, with the default set on Page
- `FindGraphOutputs(builderName: string)`
  Graph outputs as Name / DataType. Outputs carry no default, so Default is empty
- `FindGraphPages(builderName: string)`
  Pages this asset carries, naming which one mutations target. For the wider set a page can be...
- `FindGraphVariables(builderName: string, page?: string = "")`
  Graph variables on Page as Name / DataType / Default...
- `FindInterfaceInputNodes(builderName: string, interfaceName: string)`
  Ids of the input nodes an interface contributes on the build page; empty when undeclared
- `FindInterfaceOutputNodes(builderName: string, interfaceName: string)`
  Ids of the output nodes an interface contributes on the build page; empty when undeclared
