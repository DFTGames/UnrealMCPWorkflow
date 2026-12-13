# SkeletalMeshEditor.SkeletalMeshEditorSubsystem

Subsystem for exposing skeletal mesh functionality to scripts.

The functions tagged PythonCallable edit a skeletal mesh the way the Skeletal Mesh Editor does, by name: bones,
sockets, material slots, morph targets and skin weight profiles are named, and LODs and sections indexed as the
editor shows them. Asset paths are content browser virtual paths, also inside property values, which use the
Unreal text export format. Every change is one undo step, except the imports. Errors raise, with a message
starting with "[Code:Argument]", the code being InvalidArgument, NotFound, ReadOnly or OperationFailed.
Assets are not saved. They are also MCP tools (AICallable), registered with the toolset registry when the subsystem
is loaded.

The older Blueprint functions return false or log on failure instead.

Call via `call_tool` with `toolset_name="SkeletalMeshEditor.SkeletalMeshEditorSubsystem"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SkeletalMeshEditor.SkeletalMeshEditorSubsystem.<ToolName>", ...]`, several tools per call.

- `AddMaterialSlot(skeletalMesh: ref<SkeletalMesh>, slotName: string, materialPath: string)`
- `AddSocket(skeletalMesh: ref<SkeletalMesh>, socketName: string, boneName: string, transform: object, bAddToSkeleton?: bool = false)`
- `CreatePhysicsAssetAtPath(skeletalMesh: ref<SkeletalMesh>, assetPath: string, bAssign?: bool = true)`
  Creates a physics asset for the mesh, with the bodies the editor creates by default
- `GenerateLODs(skeletalMesh: ref<SkeletalMesh>, lODCount: int)`
  Sets the number of LODs, as the LOD count of the editor's details panel does: LODs added are...
- `GetLODProperties(skeletalMesh: ref<SkeletalMesh>, lODIndex: int)`
  The editable LOD settings (screen size, reduction and build settings...), with their values in...
- `GetMaterialSlotProperties(skeletalMesh: ref<SkeletalMesh>, slotName: string)`
  The editable properties of a material slot (its name, material and overlay material), with...
- `GetMeshInfo(skeletalMesh: ref<SkeletalMesh>)`
- `GetMeshProperties(skeletalMesh: ref<SkeletalMesh>)`
  The editable properties of the mesh, by name, with their values in text. The materials, LODs...
- `GetPreviewBoneTransform(skeletalMesh: ref<SkeletalMesh>, boneName: string, bWorldSpace?: bool = false)`
- `GetReferencePoseBoneTransform(skeletalMesh: ref<SkeletalMesh>, boneName: string, bComponentSpace?: bool = false)`
  The reference pose transform of a bone of the mesh, as ListBones returns it
- `GetSelectedBones(skeletalMesh: ref<SkeletalMesh>)`
  The bones selected in the Skeletal Mesh Editor the mesh is open in. Raises if the mesh is not...
- `GetSocketProperties(skeletalMesh: ref<SkeletalMesh>, socketName: string)`
  The editable properties of a socket (its transform relative to its bone), with their values in...
- `ImportLODFromFile(skeletalMesh: ref<SkeletalMesh>, lODIndex: int, filePath: string)`
  Imports a LOD from a file (FBX, glTF... as the import supports), replacing it, or adding it...
- `ImportMorphTargetFromFile(skeletalMesh: ref<SkeletalMesh>, lODIndex: int, filePath: string, morphTargetName: string)`
  Imports a morph target from a file holding the mesh of the LOD in the shape of the morph...
- `ImportSkinWeightProfileFromFile(skeletalMesh: ref<SkeletalMesh>, lODIndex: int, filePath: string, profileName: string)`
  Imports the skin weights of a LOD into a profile, created if the mesh has none of that name...
- `ListBones(skeletalMesh: ref<SkeletalMesh>)`
  The bones of the reference skeleton of the mesh, parents first, with their reference pose...
- `ListLODs(skeletalMesh: ref<SkeletalMesh>)`
- `ListMaterialSlots(skeletalMesh: ref<SkeletalMesh>)`
- `ListMorphTargets(skeletalMesh: ref<SkeletalMesh>)`
- `ListOpenMeshes()`
  The skeletal meshes open in the Skeletal Mesh Editor
- `ListSections(skeletalMesh: ref<SkeletalMesh>, lODIndex: int)`
- `ListSkinWeightProfiles(skeletalMesh: ref<SkeletalMesh>)`
- `ListSockets(skeletalMesh: ref<SkeletalMesh>)`
  The sockets of the mesh and of its skeleton
- `RemoveLOD(skeletalMesh: ref<SkeletalMesh>, lODIndex: int)`
  Removes a LOD other than the first one
- `RemoveMaterialSlot(skeletalMesh: ref<SkeletalMesh>, slotName: string)`
  Removes a material slot. The slots after it move down, and the sections using them follow
- `RemoveMorphTargets(skeletalMesh: ref<SkeletalMesh>, morphTargetNames: [string])`
