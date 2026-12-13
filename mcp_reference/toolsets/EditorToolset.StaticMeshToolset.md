# EditorToolset.StaticMeshToolset

Imports mesh files as StaticMesh assets, and inspects and modifies StaticMesh LODs,
materials, collision, Nanite, and per-quality-level Min LOD settings.

Call via `call_tool` with `toolset_name="EditorToolset.StaticMeshToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.StaticMeshToolset.<ToolName>", ...]`, several tools per call.

- `GenerateConvexCollisions(mesh: ref<StaticMesh>, hullCount?: int = 4, maxHullVerts?: int = 16, hullPrecision?: int = 100000)`
  Generates convex hull collision shapes for a static mesh...
- `GenerateLods(mesh: ref<StaticMesh>, trianglePercents: [float])`
  Auto-generates LODs for a static mesh using triangle reduction...
- `GetBounds(mesh: ref<StaticMesh>)`
  Returns the local-space bounding box of a static mesh
- `GetCollisionComplexity(mesh: ref<StaticMesh>)`
  Returns the collision trace behavior of a static mesh
- `GetLodCount(mesh: ref<StaticMesh>)`
  Returns the number of LODs in a static mesh asset
- `GetLodThresholds(mesh: ref<StaticMesh>)`
  Returns the screen-size thresholds at which each LOD becomes active...
- `GetMaterial(mesh: ref<StaticMesh>, slotName: string)`
  Returns the material assigned to a named slot on a static mesh
- `GetMaterialSlots(mesh: ref<StaticMesh>)`
  Returns the names of all material slots in a static mesh...
- `GetQualityLevelMinLod(mesh: ref<StaticMesh>)`
  Returns the per-quality-level Min LOD overrides for a static mesh...
- `GetQualityLevelMinLodDefault(mesh: ref<StaticMesh>)`
  Returns the fallback Min LOD for quality levels with no explicit override
- `GetTriangleCount(mesh: ref<StaticMesh>, lodIndex?: int = 0)`
  Returns the number of triangles in a specific LOD of a static mesh
- `GetVertexCount(mesh: ref<StaticMesh>, lodIndex?: int = 0)`
  Returns the number of vertices in a specific LOD of a static mesh
- `ImportFile(folderPath: string, assetName: string, sourceFile: string, bImportMaterials?: bool = true, bImportTextures?: bool = true, bCombineMeshes?: bool = false, bReplaceExisting?: bool = false, bSave?: bool = false, importUniformScale?: float = 1, bRecomputeNormals?: bool = true, bImportCollision?: bool = true)`
  Imports a mesh file from disk as a StaticMesh asset...
- `IsNaniteMesh(mesh: ref<StaticMesh>)`
  Returns whether this is a Nanite mesh...
- `RemoveCollisions(mesh: ref<StaticMesh>)`
  Removes all collision shapes from a static mesh
- `RemoveLods(mesh: ref<StaticMesh>)`
  Removes all auto-generated LODs from a static mesh, keeping only LOD 0
- `SetCollisionComplexity(mesh: ref<StaticMesh>, complexity: ECollisionTraceFlag)`
  Sets the collision trace behavior of a static mesh
- `SetLodThresholds(mesh: ref<StaticMesh>, thresholds: [float])`
  Sets the screen-size thresholds at which each LOD becomes active...
- `SetMaterial(mesh: ref<StaticMesh>, slotName: string, material: ref<MaterialInterface>)`
  Assigns a material to a named slot on a static mesh asset...
- `SetNaniteEnabled(mesh: ref<StaticMesh>, bEnabled: bool)`
  Enables or disables Nanite for a static mesh...
- `SetQualityLevelMinLod(mesh: ref<StaticMesh>, overrides: object)`
  Merges per-quality-level Min LOD overrides into a static mesh...
- `SetQualityLevelMinLodDefault(mesh: ref<StaticMesh>, default: int)`
  Sets the fallback Min LOD for quality levels with no explicit override...
