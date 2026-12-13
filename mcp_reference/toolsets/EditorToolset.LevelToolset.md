# EditorToolset.LevelToolset

This toolset is split across 2 files. Read these instead:

- `EditorToolset.LevelToolset.part1.md`
- `EditorToolset.LevelToolset.part2.md`

## Known quirks

- **Level saving:** in a level that uses One File Per Actor (it has a folder under `Content/__ExternalActors__`), save placed actors with `SaveActor`; the level package itself is usually not dirty.
- **Empty actors from `AddToSceneFromClass`:** see the Known quirks in `EditorToolset.ActorToolset`.
