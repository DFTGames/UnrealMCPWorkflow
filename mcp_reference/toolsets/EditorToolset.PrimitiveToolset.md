# EditorToolset.PrimitiveToolset

Provides tools for adding primitive geometry components to actors.

Call via `call_tool` with `toolset_name="EditorToolset.PrimitiveToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.PrimitiveToolset.<ToolName>", ...]`, several tools per call.

- `AddCone(actor: ref<Actor>, name: string, radius?: float = null, height?: float = null, localTransform?: object = null)`
  Adds a cone-shaped StaticMeshComponent to an actor
- `AddCube(actor: ref<Actor>, name: string, dimensions?: Vector = null, localTransform?: object = null)`
  Adds a cube-shaped StaticMeshComponent to an actor
- `AddCylinder(actor: ref<Actor>, name: string, radius?: float = null, height?: float = null, localTransform?: object = null)`
  Adds a cylinder-shaped StaticMeshComponent to an actor
- `AddSphere(actor: ref<Actor>, name: string, radius?: float = null, localTransform?: object = null)`
  Adds a sphere-shaped StaticMeshComponent to an actor
