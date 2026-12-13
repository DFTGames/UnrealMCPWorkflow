# EditorToolset.ActorToolset

Provides tools for inspecting and modifying actors, including their transforms, labels,
parent-child relationships, and components.

Call via `call_tool` with `toolset_name="EditorToolset.ActorToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.ActorToolset.<ToolName>", ...]`, several tools per call.

## Known quirks

- **Empty actors:** an `/Script/Engine.Actor` from `EditorToolset.LevelToolset.AddToSceneFromClass` gets a `DefaultSceneRoot` and an editor-only billboard, which inflates `GetActorBounds`; check component transforms instead.

## Tools

- `AddComponent(owner: ref<Object>, componentType: ref<Object>, name: string)`
  Adds a component to an actor instance or blueprint
- `AddTag(actor: ref<Actor>, tag: string)`
  Adds an Actor tag to an actor
- `Diff(oldActor: ref<Actor>, newActor: ref<Actor>)`
  Returns a human-readable text diff between two actors...
- `GetActorBounds(actor: ref<Actor>)`
  Returns the bounding box of an actor
- `GetActorTransform(actor: ref<Actor>)`
  Returns the position, rotation, and scale of an actor
- `GetCanonicalActorState(actor: ref<Actor>)`
  Returns a JSON-safe canonical form of an actor (or a Blueprint's CDO) for diffing...
- `GetComponentActor(component: ref<ActorComponent>)`
  Returns the actor that owns the specified component
- `GetComponentTransform(component: ref<SceneComponent>)`
  Returns the position, rotation, and scale of a scene component
- `GetComponents(actor: ref<Actor>, componentType?: ref<Object> = null, bIncludeEditorOnly?: bool = true)`
  Returns the components that an actor contains
- `GetLabel(actor: ref<Actor>)`
  Returns the actor's human friendly name as it appears in the editor
- `GetParentComponent(component: ref<SceneComponent>)`
  Returns the parent component that this component is attached to, if any
- `GetRootComponent(actor: ref<Actor>)`
  Returns the root component of an actor, if any
- `GetTags(actor: ref<Actor>)`
  Returns the list of Actor tags on an actor
- `GetUsedMaterials(component: ref<PrimitiveComponent>)`
  Returns the materials a component draws with, including those its slots don't list, such as...
- `HasTag(actor: ref<Actor>, tag: string)`
  Returns whether an actor has a specific Actor tag
- `LookAt(actor: ref<Actor>, target: Vector)`
  Rotates an actor so its forward vector points at a world-space position
- `RemoveComponent(component: ref<ActorComponent>)`
  Removes a component from an actor instance or blueprint. Raises if the component can't be...
- `RemoveTag(actor: ref<Actor>, tag: string)`
  Removes an Actor tag from an actor
- `SetActorTransform(actor: ref<Actor>, translation?: Vector = null, rotation?: Rotator = null, scale?: Vector = null, bWorldSpace?: bool = true)`
  Updates the position, rotation, and/or scale of an actor. Anything not provided keeps its...
- `SetComponentTransform(component: ref<SceneComponent>, translation?: Vector = null, rotation?: Rotator = null, scale?: Vector = null, bWorldSpace?: bool = true)`
  Updates the position, rotation, and/or scale of a scene component. Anything not provided keeps...
- `SetLabel(actor: ref<Actor>, label: string)`
  Sets the human-friendly name of the actor, without surrounding whitespace. Raises if the label...
- `SetParentComponent(component: ref<SceneComponent>, parent?: ref<SceneComponent> = null)`
  Sets the parent for the specified scene component...
