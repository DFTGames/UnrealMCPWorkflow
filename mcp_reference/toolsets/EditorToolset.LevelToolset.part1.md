# EditorToolset.LevelToolset

Provides tools for working with the currently loaded level, including loading levels, placing,
replacing, and removing actors, organizing and hiding actors in the outliner, looking up an OFPA
actor's asset path, and managing the world's data layers.

Call via `call_tool` with `toolset_name="EditorToolset.LevelToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.LevelToolset.<ToolName>", ...]`, several tools per call.

Known quirks for this toolset: see `EditorToolset.LevelToolset.md`.

- `AddActorsToDataLayer(actors: [ref<Actor>], assetPath: string)`
  Adds actors to a data layer, creating its instance in the current world if it has none yet...
- `AddToSceneFromAsset(assetPath: string, name: string, xform: object, parent?: ref<Actor> = null, bSnapToGround?: bool = false, bAllowSingletonDuplicate?: bool = false)`
  Creates a new actor in the scene from an asset. An asset the project's permissions hide is...
- `AddToSceneFromClass(actorType: ref<Object>, name: string, xform: object, parent?: ref<Actor> = null, bSnapToGround?: bool = false, bAllowSingletonDuplicate?: bool = false)`
  Creates a new instance of the specified Actor class at the specified transform. A class the...
- `CommitLevelInstance(levelInstance: ref<Actor>, bDiscard?: bool = false)`
  Saves or discards edits to a level instance and exits edit mode
- `CreateDataLayerAsset(assetPath: string, bIsRuntime?: bool = true)`
  Creates a new Data Layer asset in the content browser...
- `CreateLevel(levelPath: string, bWorldPartition?: bool = false)`
  Creates a new empty level asset and opens it in the editor
- `CreateLevelInstance(levelPath: string, name: string, xform: object, parent?: ref<Actor> = null)`
  Creates a Level Instance actor in the scene referencing an existing level asset
- `DeleteFolder(folderPath: string)`
  Deletes a folder from the outliner. Applies to the world's own folders only...
- `Diff(oldScenePath: string, newScenePath: string)`
  Returns a human-readable text diff between two scene asset packages, each expected to contain...
- `EditLevelInstance(levelInstance: ref<Actor>)`
  Opens a level instance for editing...
- `FindActors(filter?: ActorSearchFilter = {"root": "None", "name": "", "actorType": "None", "tag": "", "bounds": {"min": {"x": 0, "y": 0, "z": 0}, "max": {"x": 0, "y": 0, "z": 0}, "isValid": false}, "collisionChannels": [], "dataLayer": "", "levelPackage": "", "bLoadedOnly": false})`
  Searches the scene for actors that match specific criteria. Actors removed from the scene are...
- `GetActorAssetPath(actor: ref<Actor>)`
  Returns the content path that identifies this actor on disk
- `GetActorsInDataLayer(assetPath: string)`
  Returns descriptors for the loaded actors assigned to a data layer
- `GetActorsInFolder(folderPath: string, bRecursive?: bool = false, levelInstance?: ActorDesc = {"guid": "00000000000000000000000000000000", "instanceGuid": "00000000000000000000000000000000", "nativeClass": "None", "class": "None", "name": "None", "label": "None", "bounds": {"min": {"x": 0, "y": 0, "z": 0}, "max": {"x": 0, "y": 0, "z": 0}, "isValid": false}, "runtimeGrid": "None", "bIsSpatiallyLoaded": false, "bActorIsEditorOnly": false, "actorPackage": "None", "actorPath": "None", "folderPath": "None", "dataLayerAssets": []})`
  Returns descriptors for the actors in the specified outliner folder
- `GetCollisionChannels()`
  Returns all available collision channels, for use in collision-based actor searches
- `GetCurrentLevel()`
  Returns the path to the current level asset
- `GetDataLayers()`
  Returns the data layer instances in the current world
- `GetFolders(name?: string = "")`
  Returns all folders currently in use in the outliner, including those inside level instances...
- `GetLevelInstanceLevel(levelInstance: ActorDesc)`
  Returns the level a level instance places, loaded or not, without loading it
- `GetParentLevelInstance(actor: ActorDesc)`
  Returns the level instance that directly contains an actor, loaded or not
- `IsActorHidden(actor: ref<Actor>)`
  Returns whether the actor is hidden in the editor viewport and outliner
- `IsLevelInstanceLoaded(levelInstance: ref<Actor>)`
  Returns whether a level instance's level is loaded. Level instances created by other tools, or...
- `LoadLevel(levelPath: string, unsavedChangesPolicy?: ELevelEditorUnsavedChangesPolicy = "Fail")`
  Loads a level in the editor, closing the current one
- `LoadLevelInstance(levelInstance: ref<Actor>)`
  Loads a level instance's level, making its actors available as loaded actors
