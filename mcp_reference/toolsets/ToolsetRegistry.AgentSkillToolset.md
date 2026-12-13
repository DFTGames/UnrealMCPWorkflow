# ToolsetRegistry.AgentSkillToolset

Provides tools for listing, reading, and creating/updating skills.

Call via `call_tool` with `toolset_name="ToolsetRegistry.AgentSkillToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["ToolsetRegistry.AgentSkillToolset.<ToolName>", ...]`, several tools per call.

- `CreateSkill(folderPath: string, assetName: string, description: string, details: AgentSkillDetails)`
  Creates a new AgentSkill. This should ONLY be called after getting explicit direction or...
- `GetSkills(skillPaths: [string])`
  Returns detailed information about a specific set of AgentSkills
- `ListSkills()`
  Gets a summary of all AgentSkills in the project
- `UpdateSkill(skillPath: string, description: string, details: AgentSkillDetails)`
  Updates an existing AgentSkill. This should ONLY be called after getting explicit direction or...
