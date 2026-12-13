# EditorToolset.MaterialToolset

Creates and edits Material and MaterialFunction assets: their expression graphs, parameter
groups, and compiled output.

Call via `call_tool` with `toolset_name="EditorToolset.MaterialToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.MaterialToolset.<ToolName>", ...]`, several tools per call.

## Known quirks

- **Output pins:** single-output nodes (Time, Multiply, Sine, parameters) take `outputName` `""`; multi-output nodes (TextureSample, VectorParameter) take `"RGB"`, `"R"` and so on. `GetExpressionOutputNames` lists them.
- (5.8) **Constant nodes** also take `""`: passing `"RGB"` fails with `Failed to connect to material property ...`. **Constant3Vector** stores its value in property `Constant`, a LinearColor with lowercase keys `{"r","g","b","a"}`; **Constant** stores it in `R` (uppercase).
- (5.8) **`ConnectToOutput`** returns `null` on success. That is not an error.
- (5.8) **Saving:** after editing a graph, call `Recompile`, then `EditorToolset.AssetToolset.SaveAsset` (one asset path per call).
- **Material on an actor:** see the Known quirks in `EditorToolset.ObjectToolset`.

## Tools

- `AddExpression(materialOrFunction: ref<Object>, expressionClass: ref<Object>, x?: int = 0, y?: int = 0)`
  Adds a new expression node to a Material or MaterialFunction graph
- `ConnectExpressions(fromExpression: ref<MaterialExpression>, fromOutputName: string, toExpression: ref<MaterialExpression>, toInputName: string)`
  Connects an expression node's output pin to another expression node's input pin
- `ConnectToOutput(expression: ref<MaterialExpression>, outputName: string, materialProperty: EMaterialProperty)`
  Connects an expression node's output to one of the material's output properties
- `CreateFunction(folderPath: string, assetName: string)`
  Creates a new empty MaterialFunction asset
- `CreateMaterial(folderPath: string, assetName: string)`
  Creates a new empty Material asset...
- `CreateParameterCollection(folderPath: string, assetName: string)`
  Creates a new empty MaterialParameterCollection (MPC) asset...
- `DeleteExpression(materialOrFunction: ref<Object>, expression: ref<MaterialExpression>)`
  Removes an expression node from a Material or MaterialFunction graph
- `DeleteParameterGroup(materialOrFunction: ref<Object>, groupName: string)`
  Removes a parameter group, ungrouping all parameters that belong to it...
- `DeleteUnusedExpressions(material: ref<Material>)`
  Deletes all expression nodes not connected to any material output...
- `DiffFunction(oldAssetPath: string, newAssetPath: string)`
  Returns a human-readable text diff between two MaterialFunction assets
- `DiffMaterial(oldAssetPath: string, newAssetPath: string)`
  Returns a human-readable text diff between two Material assets
- `DisconnectExpressions(toExpression: ref<MaterialExpression>, toInputName: string)`
  Disconnects the input pin of an expression node, removing whatever is connected to it
- `DisconnectFromOutput(material: ref<Material>, materialProperty: EMaterialProperty)`
  Disconnects the expression currently connected to a material output property
- `GetExpressionInputNames(expression: ref<MaterialExpression>)`
  Returns the names of all input pins on a material expression node...
- `GetExpressionInputs(materialOrFunction: ref<Object>, expression: ref<MaterialExpression>)`
  Returns the current wiring of each input pin on a material expression...
- `GetExpressionOutputNames(expression: ref<MaterialExpression>)`
  Returns the names of all output pins on a material expression node...
- `GetExpressions(materialOrFunction: ref<Object>)`
  Returns all expression nodes in a Material or MaterialFunction graph
- `GetPropertyInput(material: ref<Material>, materialProperty: EMaterialProperty)`
  Returns the expression and output pin feeding a material output property...
- `GetReferencingMaterials(materialFunction: ref<MaterialFunction>)`
  Returns asset data for all Materials that reference this MaterialFunction
- `GetStatistics(material: ref<MaterialInterface>)`
  Returns compiled shader statistics for a Material or MaterialInstance on the current shader...
- `LayoutExpressions(materialOrFunction: ref<Object>)`
  Automatically arranges all expression nodes in a Material or MaterialFunction graph
- `ListExpressionClasses(materialOrFunction: ref<Object>, search?: string = "")`
  Returns MaterialExpression subclasses valid for the given context...
- `ListParameterGroups(materialOrFunction: ref<Object>)`
  Returns the unique parameter group names defined in a Material or MaterialFunction...
- `Recompile(materialOrFunction: ref<Object>)`
  Recompiles a Material or MaterialFunction after edits...
- `RenameParameterGroup(materialOrFunction: ref<Object>, oldName: string, newName: string)`
  Renames a parameter group across all parameter expressions in a Material or MaterialFunction...
