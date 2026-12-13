# FileSystemToolset.FileSystemToolset

Reads and manages files and directories, edits text, and downloads HTTPS resources.
Relative native paths use the current working directory; absolute native paths are unrestricted.
Mounted Unreal paths use content directories. Unmounted plugin paths that the plugin manager finds use plugin directories. /Saved uses the project Saved directory.
Use file:// when an absolute native path overlaps an Unreal virtual path.

Call via `call_tool` with `toolset_name="FileSystemToolset.FileSystemToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["FileSystemToolset.FileSystemToolset.<ToolName>", ...]`, several tools per call.

- `CreateDirectory(path: string)`
  Creates a directory and any missing parents. A directory that already exists is a success
- `DeleteFile(path: string)`
  Deletes one file. Directories are rejected. Recursive deletion is unavailable...
- `DownloadUrl(url: string, destinationPath: string, bOverwrite: bool)`
  Downloads an HTTPS URL to a file. Redirects are not followed. Responses above 1 GiB are...
- `EditTextByAnchor(path: string, anchorText: string, newText: string, editMode: EFileSystemEditMode)`
  Edits the unique occurrence of a piece of text. Source files and results above 1 MiB are...
- `EditTextByLineRange(path: string, firstLine: int, lastLine: int, newText: string, editMode: EFileSystemEditMode)`
  Edits an inclusive range of one-based lines. Source files and results above 1 MiB are...
- `ListDirectory(path: string, firstEntry?: int = 1, maximumEntries?: int = 1000)`
  Lists a range from the immediate contents of a directory. Directories with more than 100000...
- `ReadTextFile(path: string, firstLine?: int = 1, maximumLines?: int = 1000, continuationCursor?: string = "", maximumResponseCharacters?: int = 80000)`
  Reads lines or fragments without line numbers, budgeting the complete JSON response for EDA...
- `ResolvePath(path: string)`
  Resolves a native path, Unreal virtual-content path, or plugin path that the plugin manager...
- `WriteTextFile(path: string, contents: string, bOverwrite: bool)`
  Writes a complete UTF-8 text file and creates missing parent directories. Existing read-only...
