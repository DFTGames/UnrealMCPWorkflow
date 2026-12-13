# EditorToolset.EditorAppToolset

This toolset is split across 2 files. Read these instead:

- `EditorToolset.EditorAppToolset.part1.md`
- `EditorToolset.EditorAppToolset.part2.md`

## Known quirks

- **Builds:** `ExitEditor` (without discarding) closes the editor for a full build; wait for the process to exit first.
- **PIE:** `StartPIE` / `StopPIE` run the current level. For screenshots, see the Known quirks in `SceneCaptureToolset.SceneCaptureToolset`; for console commands, see the Known quirks in `Engine.ConsoleSubsystem`.
