# EditorToolset.SkeletalMeshToolset

Imports mesh files as SkeletalMesh assets, and inspects and modifies a SkeletalMesh's LODs,
materials, bone hierarchy, physics asset, morph targets, and sockets.

Call via `call_tool` with `toolset_name="EditorToolset.SkeletalMeshToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.SkeletalMeshToolset.<ToolName>", ...]`, several tools per call.

- `AddSocket(mesh: ref<SkeletalMesh>, socketName: string, boneName: string)`
  Adds a named socket to a skeletal mesh attached to a bone...
- `AssignPhysicsAsset(mesh: ref<SkeletalMesh>, physicsAsset: ref<PhysicsAsset>)`
  Assigns a physics asset to a skeletal mesh...
- `GetBoneChildren(mesh: ref<SkeletalMesh>, boneName: string)`
  Returns the direct children of a bone
- `GetBoneNames(mesh: ref<SkeletalMesh>)`
  Returns the names of all bones in a skeletal mesh in hierarchy order...
- `GetBoneParent(mesh: ref<SkeletalMesh>, boneName: string)`
  Returns the name of a bone's parent, or an empty string for the root bone
- `GetBounds(mesh: ref<SkeletalMesh>)`
  Returns the local-space bounding volume of a skeletal mesh...
- `GetLodCount(mesh: ref<SkeletalMesh>)`
  Returns the number of LODs in a skeletal mesh asset
- `GetMaterial(mesh: ref<SkeletalMesh>, slotName: string)`
  Returns the material assigned to a named slot on a skeletal mesh
- `GetMaterialSlots(mesh: ref<SkeletalMesh>)`
  Returns the names of all material slots in a skeletal mesh...
- `GetMorphTargetNames(mesh: ref<SkeletalMesh>)`
  Returns the names of all morph targets on a skeletal mesh...
- `GetPhysicsAsset(mesh: ref<SkeletalMesh>)`
  Returns the physics asset assigned to a skeletal mesh...
- `GetSectionCount(mesh: ref<SkeletalMesh>, lodIndex?: int = 0)`
  Returns the number of sections in a specific LOD of a skeletal mesh...
- `GetSkeleton(mesh: ref<SkeletalMesh>)`
  Returns the skeleton asset associated with a skeletal mesh...
- `GetSocketBone(mesh: ref<SkeletalMesh>, socketName: string)`
  Returns the name of the bone that a socket is attached to
- `GetSocketNames(mesh: ref<SkeletalMesh>)`
  Returns the names of all sockets on a skeletal mesh...
- `GetSocketTransform(mesh: ref<SkeletalMesh>, socketName: string)`
  Returns the local transform of a socket relative to its parent bone
- `GetVertexCount(mesh: ref<SkeletalMesh>, lodIndex?: int = 0)`
  Returns the number of vertices in a specific LOD of a skeletal mesh
- `ImportFile(folderPath: string, assetName: string, sourceFile: string, skeleton?: ref<Skeleton> = null, bImportMaterials?: bool = true, bImportTextures?: bool = true, bImportAnimations?: bool = true, bCreatePhysicsAsset?: bool = true, bReplaceExisting?: bool = false, bSave?: bool = false)`
  Imports a mesh file from disk as a SkeletalMesh asset...
- `RemoveSocket(mesh: ref<SkeletalMesh>, socketName: string)`
  Removes a named socket from a skeletal mesh
- `RenameSocket(mesh: ref<SkeletalMesh>, oldName: string, newName: string)`
  Renames a socket on a skeletal mesh
- `SetMaterial(mesh: ref<SkeletalMesh>, slotName: string, material: ref<MaterialInterface>)`
  Assigns a material to a named slot on a skeletal mesh asset...
- `SetSocketTransform(mesh: ref<SkeletalMesh>, socketName: string, translation?: Vector = null, rotation?: Rotator = null, scale?: Vector = null)`
  Sets the local transform of a socket relative to its parent bone. Anything not provided keeps...
