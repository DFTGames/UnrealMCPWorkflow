# SkeletalMeshEditor.SkeletalMeshEditorSubsystem (part 2 of 2)

- `RemoveSkinWeightProfile(skeletalMesh: ref<SkeletalMesh>, profileName: string, lODIndex?: int = -1)`
  Removes the weights of a profile for one LOD, or the whole profile
- `RemoveSockets(skeletalMesh: ref<SkeletalMesh>, socketNames: [string])`
  Removes sockets from the mesh, and from its skeleton for the sockets it has
- `RenameMorphTarget(skeletalMesh: ref<SkeletalMesh>, morphTargetName: string, newName: string)`
- `ResetPreviewBoneTransforms(skeletalMesh: ref<SkeletalMesh>, boneNames: [string])`
  Puts bones of the preview pose back to the pose without edits
- `SetLODProperties(skeletalMesh: ref<SkeletalMesh>, lODIndex: int, properties: object)`
  Sets properties GetLODProperties lists, all or none. New reduction settings apply when the...
- `SetMaterialSlotProperties(skeletalMesh: ref<SkeletalMesh>, slotName: string, properties: object)`
  Sets properties GetMaterialSlotProperties lists, all or none
- `SetMeshProperties(skeletalMesh: ref<SkeletalMesh>, properties: object)`
  Sets properties GetMeshProperties lists, all or none: every value is checked before any is set
- `SetPreviewBoneTransform(skeletalMesh: ref<SkeletalMesh>, boneName: string, transform: object, bWorldSpace?: bool = false)`
  Moves a bone of the preview pose, its children following
- `SetSectionMaterialSlot(skeletalMesh: ref<SkeletalMesh>, lODIndex: int, sectionIndex: int, materialSlotName: string)`
- `SetSectionSettings(skeletalMesh: ref<SkeletalMesh>, lODIndex: int, sectionIndex: int, settings: SkeletalMeshEditorSectionSettings)`
  Sets the settings of a section, e.g. edited from the ones ListSections returns
- `SetSelectedBones(skeletalMesh: ref<SkeletalMesh>, boneNames: [string])`
  Selects bones in the Skeletal Mesh Editor the mesh is open in, replacing the selection. Raises...
- `SetSocketBone(skeletalMesh: ref<SkeletalMesh>, socketName: string, boneName: string)`
  Attaches a socket to another bone, keeping its transform relative to the bone
- `SetSocketName(skeletalMesh: ref<SkeletalMesh>, socketName: string, newName: string)`
  Renames a socket, and the preview assets attached to it follow. A mesh socket overriding a...
- `SetSocketProperties(skeletalMesh: ref<SkeletalMesh>, socketName: string, properties: object)`
  Sets properties GetSocketProperties lists, all or none
