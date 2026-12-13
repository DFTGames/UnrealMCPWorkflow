# MetaSoundToolset.MetaSoundDiscoveryToolset

What a MetaSound graph can be built from -- node classes, interfaces, data types and pages.

Read-only and builder-agnostic: callable before any builder exists.

Call via `call_tool` with `toolset_name="MetaSoundToolset.MetaSoundDiscoveryToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["MetaSoundToolset.MetaSoundDiscoveryToolset.<ToolName>", ...]`, several tools per call.

- `DescribeNodeClass(namespace: string, name: string, variant: string)`
  A registered class's default pins, without adding a node. Resolves the highest version. Errors...
- `FindGraphMemberDataTypes(pattern: string)`
  Lists the data types a graph input, output or variable can use, sorted by name. Array types...
- `FindNodeClasses(pattern: string, inputs: [string], outputs: [string], bIncludeNonAddable?: bool = false, maxResults?: int = 20, firstResult?: int = 0, maxPerGroup?: int = 8)`
  Registered node classes matching Pattern, best first, one group per node. Highest versions...
- `FindRegisteredPages()`
  Page names the project declares, Default first -- the set AddGraphPage draws from. A name...
- `GetAllInterfaces()`
  Returns every registered interface at its highest version, sorted by name. Deprecated...
- `GetDataTypeInfo(dataTypeName: string)`
  Returns one registered data type. Array types and types that only node pins use are accepted...
- `GetInterfaceInfo(interfaceName: string)`
  Returns the highest registered version of one interface: its inputs, outputs, description and...
