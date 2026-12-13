# ConfigSettingsToolset.ConfigSettingsToolset

Tools for listing, inspecting, and editing Config Settings sections

Call via `call_tool` with `toolset_name="ConfigSettingsToolset.ConfigSettingsToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["ConfigSettingsToolset.ConfigSettingsToolset.<ToolName>", ...]`, several tools per call.

- `GetSectionPropertyValues(containerName: string, categoryName: string, sectionName: string, propertyNames: [string])`
  Returns the current values of the specified properties as a JSON object
- `GetSectionSchema(containerName: string, categoryName: string, sectionName: string)`
  Returns a JSON Schema describing the user-visible properties of a settings section. The schema...
- `GetSupportedPlatforms()`
  Returns the platforms the project declares support for in its .uproject file
- `ListAvailablePlatforms()`
  Lists the platforms a project can declare support for, the choices in the Project Settings...
- `ListCategories(containerName: string)`
  Lists the names of all categories within a settings container, sorted alphabetically
- `ListContainers()`
  Lists the names of all known settings containers, sorted alphabetically. Common containers are...
- `ListSections(containerName: string, categoryName: string)`
  Lists the names of all sections within a settings category, sorted alphabetically
- `ResetSectionToDefaults(containerName: string, categoryName: string, sectionName: string)`
  Resets the settings in a section to their default values. Project sections saved to a...
- `SaveSection(containerName: string, categoryName: string, sectionName: string)`
  Saves the settings in a section. The default config file is checked out first when source...
- `SearchSettings(query: string)`
  Finds settings by the label shown in the Settings editor, the property name, the tooltip, or...
- `SetSectionProperties(containerName: string, categoryName: string, sectionName: string, propertiesJson: string)`
  Sets one or more properties on a settings section from a JSON object and saves. PropertiesJson...
- `SetSupportedPlatforms(platforms: [string])`
  Replaces the platforms the project declares support for and saves the .uproject file, checking...
