# AgentPluginToolset.AgentPluginToolset

Reads Claude and Codex plugins, skills, and agents from configured directories, plus CLAUDE.md and AGENTS.md from the current working directory.
File edits appear on the next call. Configured directories are trusted instruction sources.

Call via `call_tool` with `toolset_name="AgentPluginToolset.AgentPluginToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["AgentPluginToolset.AgentPluginToolset.<ToolName>", ...]`, several tools per call.

- `GetCapabilities(capabilityIds: [string])`
  Returns details for specific capabilities. Discovery fails after 60 seconds
- `ListCapabilities()`
  Lists available capabilities from the current agent plugin directories and working directory...
