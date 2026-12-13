# MetaSoundToolset.MetaSoundAuthoringToolset

Create MetaSound builders and edit their graphs.

Every mutating tool takes a list, so a graph is described in one call rather than one per node
and one per edge.

Edits land on one page, chosen at attach and moved only by SetBuildPage. A mutator's optional Page
is checked, never applied: a wrong page fails the call rather than editing the wrong graph. Every
result names the page it targeted.

Call via `call_tool` with `toolset_name="MetaSoundToolset.MetaSoundAuthoringToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["MetaSoundToolset.MetaSoundAuthoringToolset.<ToolName>", ...]`, several tools per call.

- `AddGraphInputs(builderName: string, inputs: [MetaSoundToolsetGraphMember], page?: string = "")`
  Declares graph inputs. Each becomes a node whose ref is the input's own name
- `AddGraphOutputs(builderName: string, outputs: [MetaSoundToolsetGraphMember], page?: string = "")`
  Declares graph outputs. Each becomes a node whose ref is the output's own name. A Source's...
- `AddGraphPage(builderName: string, page: string, bDuplicateLastGraph?: bool = true, bSetAsBuildPage?: bool = true)`
  Adds a paged graph. Page must be declared (FindRegisteredPages) and not already carried (the...
- `AddGraphVariables(builderName: string, variables: [MetaSoundToolsetGraphMember], page?: string = "")`
  Declares graph variables, which carry state across blocks. Referenced by name thereafter
- `AddNodes(builderName: string, nodes: [MetaSoundToolsetNodeSpec], page?: string = "")`
  Adds nodes by registered class. Returns each new node's ref in the report's Nodes
- `AddVariableNodes(builderName: string, nodes: [MetaSoundToolsetVariableNodeSpec], page?: string = "")`
  Adds Set / Get / Delayed-Get nodes for already-declared graph variables
- `AttachBuilderToAsset(assetPath: string, builderName: string, page: string)`
  Attaches an editable builder to an existing MetaSound under BuilderName, targeting Page...
- `BuildToAsset(builderName: string, assetName: string, packagePath: string, author: string)`
  Writes the builder to a NEW asset on disk. Returns the new asset's object path. On an attached...
- `ClearPins(builderName: string, pins: [MetaSoundToolsetPinRef], page?: string = "")`
  Removes every edge touching the named pins, without knowing what is wired to them. An input...
- `CommitBuilderToAsset(builderName: string)`
  Saves an attached builder's edits back to its source asset and re-registers its graph, so the...
- `Connect(builderName: string, connections: [MetaSoundToolsetConnection], page?: string = "")`
  Wires outputs to inputs. Every edge is resolved before any is made...
- `CreatePatchBuilder(builderName: string)`
  Creates a Patch builder registered under BuilderName. Persists for the session. No built-in...
- `CreatePatchPresetBuilder(presetName: string, referencedPatchPath: string)`
  Same contract as CreateSourcePresetBuilder, for MetaSoundPatch parents
- `CreateSourceBuilder(builderName: string, outputFormat?: EMetaSoundOutputAudioFormat = "Mono", bIsOneShot?: bool = true)`
  Creates a Source builder registered under BuilderName. Persists for the session...
- `CreateSourcePresetBuilder(presetName: string, referencedSourcePath: string)`
  Creates a Source preset over an existing MetaSoundSource. The returned record's inputs are the...
- `DetachBuilderFromAsset(builderName: string)`
  Unregisters an attached builder and drops its attachment record. Returns BuilderName...
- `Disconnect(builderName: string, connections: [MetaSoundToolsetConnection], page?: string = "")`
  Removes specific edges. Takes the same records a read reports
- `FindMetaSoundAssets(pattern: string, maxResults?: int = 50, firstResult?: int = 0)`
  MetaSound assets in content, ordered by path. Where preset authoring starts: each can parent a...
- `LayoutGraph(builderName: string, page?: string = "")`
  Arranges the targeted page left to right by connection depth, discarding manual arrangement...
- `RemoveGraphPage(builderName: string, page: string)`
  Removes a paged graph. Removing the targeted page moves the builder to an adjacent one...
- `RemoveGraphVariables(builderName: string, variables: [string], page?: string = "")`
  Removes graph variables, every Set and Get node bound to them, and the edges those carried...
- `RemoveNodes(builderName: string, nodes: [string], bRemoveUnusedDependencies?: bool = true, page?: string = "")`
  Removes nodes and every edge touching them. Refs are stale afterwards. Removing an...
