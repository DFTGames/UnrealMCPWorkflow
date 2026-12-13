# editor_toolset.toolsets.blueprint_diff.BlueprintDiffTools

Compares versions of a Blueprint and writes the changed graphs as HTML that looks like the
Blueprint editor, using the same node matching as the editor's Diff window. Versions come from
the workspace, from depot revisions, or from a changelist's before and after files.

Call via `call_tool` with `toolset_name="editor_toolset.toolsets.blueprint_diff.BlueprintDiffTools"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["editor_toolset.toolsets.blueprint_diff.BlueprintDiffTools.<ToolName>", ...]`, several tools per call.

- `diff_blueprint_html(asset_path: string, output_path: string, revision?: string = "", fragment?: bool = false)`
  Diffs the workspace version of a Blueprint against a depot revision and writes HTML
- `diff_blueprint_revisions_html(asset_path: string, old_revision: string, new_revision: string, output_path: string, fragment?: bool = false)`
  Diffs two depot revisions of a Blueprint and writes HTML
- `diff_changelist_blueprints_html(changelist: int, output_dir: string, fragment?: bool = true)`
  Writes one HTML diff per Blueprint asset that a changelist modifies...
