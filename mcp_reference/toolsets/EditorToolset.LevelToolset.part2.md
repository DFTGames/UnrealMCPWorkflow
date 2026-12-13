# EditorToolset.LevelToolset (part 2 of 2)

Known quirks for this toolset: see `EditorToolset.LevelToolset.md`.

- `MergeActors(actors: [ref<StaticMeshActor>], outputPath: string, name?: string = "", bDestroySourceActors?: bool = false)`
  Merges multiple StaticMesh actors into a single mesh asset and actor
- `RemoveActorsFromDataLayer(actors: [ref<Actor>], assetPath: string)`
  Removes actors from a data layer. Actors not in the layer are left unchanged
- `RemoveFromScene(actor: ref<Actor>)`
  Deletes an actor from the scene
- `RenameFolder(oldPath: string, newPath: string)`
  Renames a folder in the outliner. Applies to the world's own folders only...
- `ReplaceActorsWithAsset(actors: [ref<Actor>], assetPath: string, bCopySourceProperties?: bool = true)`
  Replaces actors in the scene with new actors created from an asset (e.g. a static mesh...
- `ReplaceActorsWithClass(actors: [ref<Actor>], actorType: ref<Object>)`
  Replaces actors in the scene with new instances of a native Actor class, matching the editor's...
- `SaveActor(actor: ref<Actor>)`
  Saves the actor to disk
- `SaveCurrentLevel()`
  Saves the current level together with its unsaved external packages, such as One File Per...
- `SetActorFolder(actor: ref<Actor>, folderPath: string)`
  Assigns an actor to the specified folder in the outliner...
- `SetActorHidden(actor: ref<Actor>, bHidden: bool)`
  Shows or hides the actor in the editor viewport and outliner...
- `SweepWorld(start: Vector, end: Vector, radius: float, halfHeight?: float = null, actorsToIgnore?: [ref<Actor>] = null, collisionProfile?: string = null)`
  Sweeps an upright capsule through the world and returns the first blocking hit
- `TraceWorld(start: Vector, end: Vector, actorsToIgnore?: [ref<Actor>] = null, collisionProfile?: string = null)`
  Traces a line through the world and returns the first blocking hit
- `UnloadLevelInstance(levelInstance: ref<Actor>)`
  Unloads a level instance's level
