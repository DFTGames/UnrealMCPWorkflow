# PhysicsToolsets.PhysicsAssetToolset

Provides tools for creating and managing Physics Assets.

This is a name-addressed wrapper over UPhysicsAssetEditorSubsystem in the engine
PhysicsAssetEditor module, which is where all the work actually happens.
Bodies are addressed by bone name and shapes by shape name rather than by index, because
indices shift whenever something is deleted and names are what an agent can reason about.
Argument validation and the script errors stay here, the editing is all forwarded.

Call via `call_tool` with `toolset_name="PhysicsToolsets.PhysicsAssetToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["PhysicsToolsets.PhysicsAssetToolset.<ToolName>", ...]`, several tools per call.

- `AddBody(physicsAsset: ref<PhysicsAsset>, boneName: string)`
  Adds a new empty body for the given bone
- `AddConstraint(physicsAsset: ref<PhysicsAsset>, bone1Name: string, bone2Name: string)`
  Adds a new constraint between two bodies. Both bodies must already exist
- `CreateFromMesh(meshPath: string, bAssignToMesh: bool)`
  Creates a physics asset from a skeletal mesh, auto-generating collision bodies for each bone...
- `GetBodyMassScale(physicsAsset: ref<PhysicsAsset>, boneName: string)`
  Returns the mass-scale multiplier for the given body
- `GetBodyNames(physicsAsset: ref<PhysicsAsset>)`
  Returns the bone name for each rigid body in a physics asset
- `GetBodyPhysicsMode(physicsAsset: ref<PhysicsAsset>, boneName: string)`
  Returns the physics simulation mode for the given body
- `GetBodyShapes(physicsAsset: ref<PhysicsAsset>, boneName: string)`
  Returns all collision shapes assigned to a body, whatever their type. Spheres, capsules, boxes...
- `GetConstraints(physicsAsset: ref<PhysicsAsset>)`
  Returns all constraints in the physics asset with their current angular limits
- `RemoveBody(physicsAsset: ref<PhysicsAsset>, boneName: string)`
  Removes the body for the given bone along with any constraints that reference it. Raises a...
- `RemoveConstraint(physicsAsset: ref<PhysicsAsset>, bone1Name: string, bone2Name: string)`
  Removes the constraint between two bodies
- `RemoveShape(physicsAsset: ref<PhysicsAsset>, boneName: string, shapeName: string)`
  Removes a collision primitive from a body by name
- `SetBodyMassScale(physicsAsset: ref<PhysicsAsset>, boneName: string, massScale: float)`
  Sets the mass-scale multiplier for the given body
- `SetBodyPhysicsMode(physicsAsset: ref<PhysicsAsset>, boneName: string, mode: EBodyPhysicsMode)`
  Sets the physics simulation mode for the given body
- `SetBox(physicsAsset: ref<PhysicsAsset>, boneName: string, shapeName: string, center: Vector, rotation: Rotator, extentX: float, extentY: float, extentZ: float)`
  Adds or replaces a box collision primitive on a body. If any shape with the given name already...
- `SetCapsule(physicsAsset: ref<PhysicsAsset>, boneName: string, shapeName: string, center: Vector, rotation: Rotator, radius: float, length: float)`
  Adds or replaces a capsule collision primitive on a body. If any shape with the given name...
- `SetConstraintLimits(physicsAsset: ref<PhysicsAsset>, info: PhysicsConstraintInfo)`
  Updates the angular limits for an existing constraint
- `SetSphere(physicsAsset: ref<PhysicsAsset>, boneName: string, shapeName: string, center: Vector, radius: float)`
  Adds or replaces a sphere collision primitive on a body. If any shape with the given name...
