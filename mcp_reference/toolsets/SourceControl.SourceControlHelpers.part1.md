# SourceControl.SourceControlHelpers

Editor source control common functionality.
Functions tagged AICallable are also exposed over MCP as the toolset "SourceControl.SourceControlHelpers".

@note Many of these source control methods use *smart* file strings which can be one of:
- fully qualified path
- relative path
- long package name
- asset path
- export text path (often stored on clipboard)

For example:
- D:\Epic\Dev-Ent\Projects\Python3rdBP\Content\Mannequin\Animations\ThirdPersonIdle.uasset
- Content\Mannequin\Animations\ThirdPersonIdle.uasset
- /Game/Mannequin/Animations/ThirdPersonIdle
- /Game/Mannequin/Animations/ThirdPersonIdle.ThirdPersonIdle
- AnimSequence'/Game/Mannequin/Animations/ThirdPersonIdle.ThirdPersonIdle'

Call via `call_tool` with `toolset_name="SourceControl.SourceControlHelpers"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SourceControl.SourceControlHelpers.<ToolName>", ...]`, several tools per call.

- `Add(files: [string])`
  Adds files to source control; they are added on the next submit. Async: await the result. The...
- `CheckOut(files: [string])`
  Checks files out, so they can be edited and submitted. Async: await the result. The provider...
- `CreateBranch(branchName: string, repository?: string = "")`
  Creates a branch off the current branch. Async: await the result. Does not change local files...
- `CreateChangelist(assetPaths: [string], description: string)`
  Creates a new pending changelist and moves the specified files into it. Async: await the...
- `Delete(files: [string])`
  Marks files for delete and removes them from disk, discarding any unsaved changes in their...
- `DeleteBranch(branch: string, repository?: string = "")`
  Deletes a branch for every user. Providers that keep history may archive it instead. Async:...
- `Download(file: string, revision?: string = "", destination?: string = "")`
  Downloads a revision of a file to a local path, without changing the workspace. Async: await...
- `EditChangelistDescription(changelistId: string, description: string)`
  Replaces the description of a pending changelist. Async: await the result. The default...
- `GetAssetSourceControlState(assetPath: string)`
  Returns the source-control state for an asset. Blocks until the provider answers. Does not...
- `GetChangelistFiles(changelistId: string)`
  Lists the files in a pending changelist, including files that are not content. Raises when...
- `GetCheckedOutAssets()`
  Returns the content paths of all assets you currently have open in source control (checked...
- `ListAssetRevisions(assetPath: string)`
  Returns the source-control revision history for an asset, newest first. Async: await the...
- `ListBranches(repository?: string = "")`
  Lists the branches of a repository. Async: await the result
- `ListChangelists()`
  Lists the pending changelists, including the default changelist. Raises when source control is...
- `ListSubmittedChangelists(revision?: string = "", length?: int = 100, repository?: string = "")`
  Lists submitted changelists, one page at a time, in the order the provider reports them...
- `LoadAssetRevision(assetPath: string, revision?: string = "")`
  Loads a historical revision of an asset alongside the currently loaded one. Async: await the...
- `MergeBranch(branch: string, repository?: string = "")`
  Merges the head of another branch into the current branch and reloads the loaded packages the...
- `MoveFilesToChangelist(changelistId: string, files: [string])`
  Moves files into an existing pending changelist. Async: await the result
- `PushBranch(branch: string, repository?: string = "")`
  Pushes a branch to the server. Async: await the result. Does not change local files
- `QueryBranch(branch?: string = "", repository?: string = "")`
  Gets the details of a branch. Async: await the result
- `QueryChangedFiles(files: [string], baseRevision: string, targetRevision: string)`
  Lists the files that changed between two revisions, for example as listed by...
- `QueryChangelistDetails(revision: string, repository?: string = "")`
  Gets the details of a submitted changelist, such as its description, author and date. Async:...
- `QueryFileLocations(files: [string])`
  Gets where files are in revision control: their path on the revision control server. Async:...
- `QueryHistory(file: string)`
  Gets the revision history of any file, such as a Verse file, a project file or an asset...
- `QueryProvider(repository?: string = "")`
  Gets the status the provider reports for a repository, for example the current branch, user...
