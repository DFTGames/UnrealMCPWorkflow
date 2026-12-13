# EditorToolset.SoundWaveToolset

Imports audio files as SoundWave assets, and exports SoundWave assets to WAV files on disk.

Call via `call_tool` with `toolset_name="EditorToolset.SoundWaveToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.SoundWaveToolset.<ToolName>", ...]`, several tools per call.

- `ExportWav(soundWave: ref<SoundWave>, filePath: string)`
  Exports a SoundWave to a .wav file on disk
- `ImportFile(folderPath: string, assetName: string, sourceFile: string, bReplaceExisting?: bool = false, bSave?: bool = false)`
  Imports an audio file from disk as a SoundWave asset...
