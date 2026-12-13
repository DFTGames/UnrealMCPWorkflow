# AIModuleToolset.EnvironmentQueryToolset

Inspect and edit Environment Query (EQS) assets in the editor: create a query, add and arrange its
options (each option runs one generator) and each option's tests, enable or disable tests, and read
the generator and test instances that hold the settings.

Call via `call_tool` with `toolset_name="AIModuleToolset.EnvironmentQueryToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["AIModuleToolset.EnvironmentQueryToolset.<ToolName>", ...]`, several tools per call.

- `AddOption(query: ref<EnvQuery>, generatorClass: ref<EnvQueryGenerator>, index?: int = -1)`
  Adds an option to the query. An option wraps one generator that produces the items to score
- `AddTest(option: ref<EnvironmentQueryGraphNode>, testClass: ref<EnvQueryTest>, index?: int = -1)`
  Adds a test to an option. Tests filter and score the option's generated items
- `CreateEnvironmentQuery(folderPath: DirectoryPath, assetName: string)`
  Creates a new Environment Query asset
- `GetGenerator(option: ref<EnvironmentQueryGraphNode>)`
  Returns the generator instance wrapped by an option. This is the object that holds the...
- `GetOptionGraphNodes(query: ref<EnvQuery>)`
  Returns the query's option graph nodes, in order
- `GetOptionInstance(option: ref<EnvironmentQueryGraphNode>)`
  Returns the option instance a graph node wraps
- `GetRootGraphNode(query: ref<EnvQuery>)`
  Returns the query's root graph node. Options connect to it
- `GetTestGraphNodes(option: ref<EnvironmentQueryGraphNode>)`
  Returns the test subnode graph nodes attached to an option, in order
- `GetTestInstance(test: ref<EnvironmentQueryGraphNode>)`
  Returns the test instance a graph node wraps. This is the object that holds the test's...
- `MoveOption(query: ref<EnvQuery>, option: ref<EnvironmentQueryGraphNode>, newIndex: int)`
  Reorders an option among its siblings. Option order is the tie-break order the query runs them...
- `MoveTest(option: ref<EnvironmentQueryGraphNode>, test: ref<EnvironmentQueryGraphNode>, index: int)`
  Reorders a test among its siblings without recreating it, so its settings are kept. Test order...
- `RemoveOption(option: ref<EnvironmentQueryGraphNode>)`
  Removes an option and its tests
- `RemoveTest(option: ref<EnvironmentQueryGraphNode>, test: ref<EnvironmentQueryGraphNode>)`
  Removes a test from its option
- `SetTestEnabled(test: ref<EnvironmentQueryGraphNode>, bEnabled: bool)`
  Enables or disables a test. A disabled test stays on the option but is excluded from the built...
