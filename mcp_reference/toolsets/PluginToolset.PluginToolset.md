# PluginToolset.PluginToolset

Tools for creating, editing, enabling, and querying Unreal plugins

Call via `call_tool` with `toolset_name="PluginToolset.PluginToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["PluginToolset.PluginToolset.<ToolName>", ...]`, several tools per call.

## Known quirks

- **Default-on plugins:** `SetPluginEnabled` on a plugin the engine enables by default (such as Paper2D) returns `false` and writes nothing to the `.uproject`; add the entry by hand to make it explicit.

## Tools

- `AddAdditionalPluginDirectory(directory: string)`
  Adds a directory the project searches for plugins, saves the .uproject file, and rescans so...
- `AddDisallowedPlugin(pluginName: string, disallowedPluginName: string, comment: string)`
  Adds an entry to a plugin's DisallowedPlugins array in its .uplugin file, or updates its...
- `AddPluginDependency(pluginName: string, dependencyName: string, bOptional: bool, bEnabled: bool, bActivate: bool)`
  Adds a dependency entry to a plugin's Plugins array in its .uplugin file. No-ops if a...
- `CreatePlugin(pluginName: string, pluginVersePath?: string = null, relativePluginLocation: string, bPlaceInEngine: bool, templateInfo: PluginTemplateDescriptionToolsetInfo, description: string, pythonScriptAdditionalArgs: string)`
  Creates a new plugin from a template and loads it into the editor. Use...
- `GetAdditionalPluginDirectories()`
  Lists the extra directories the project searches for plugins (the .uproject's...
- `GetDisallowedPlugins(pluginName: string)`
  Returns the entries from a plugin's DisallowedPlugins array in its .uplugin file
- `GetPluginDependencies(pluginName: string, bEffectiveOnly?: bool = false)`
  Returns the dependency entries from a plugin's Plugins array in its .uplugin file
- `GetPluginDependents(pluginName: string)`
  Returns the names of all discovered plugins that declare a dependency on the given plugin
- `GetPluginDescriptor(pluginName: string)`
  Gets the editable descriptor fields for a discovered plugin
- `GetPluginForAsset(assetPath: string)`
  Returns the name of the enabled plugin whose content mount point contains the given asset...
- `GetPluginInfo(pluginName: string)`
  Gets metadata for a discovered plugin, including description, version, base directory, content...
- `GetPluginTemplateDescriptions()`
  Returns the list of available plugin templates. Pass one of the results to CreatePlugin to...
- `IsEnabled(pluginName: string)`
  Checks whether a discovered plugin is currently enabled
- `IsPluginCreationAllowed()`
  Checks whether the editor settings permit plugin creation from the plugin browser
- `IsPluginModificationAllowed()`
  Checks whether the editor settings permit modifying plugins from the plugin browser
- `ListDiscoveredPlugins()`
  Lists the names of all discovered plugins (enabled and disabled), sorted alphabetically
- `ListEnabledPlugins()`
  Lists the names of all enabled plugins, sorted alphabetically
- `RemoveAdditionalPluginDirectory(directory: string)`
  Removes a directory the project searches for plugins, saves the .uproject file, and rescans...
- `RemoveDisallowedPlugin(pluginName: string, disallowedPluginName: string)`
  Removes an entry from a plugin's DisallowedPlugins array in its .uplugin file
- `RemovePluginDependency(pluginName: string, dependencyName: string)`
  Removes a dependency entry from a plugin's Plugins array in its .uplugin file
- `SetPluginEnabled(pluginName: string, bEnabled: bool)`
  Enables or disables a plugin in the project and saves the .uproject file, checking it out via...
- `UpdatePluginDependency(pluginName: string, dependencyName: string, bOptional?: bool = null, bEnabled?: bool = null, bActivate?: bool = null)`
  Changes the settings of an existing dependency entry in a plugin's Plugins array in its...
- `UpdatePluginDescriptor(pluginName: string, newDescriptor: PluginDescriptorToolsetInfo)`
  Updates a plugin's descriptor fields and writes them to its .uplugin file. Checks out the file...
- `ValidateNewPluginNameAndLocation(pluginName: string, relativePluginLocation: string, bPlaceInEngine: bool, templateInfo: PluginTemplateDescriptionToolsetInfo)`
  Validates that PluginName and RelativePluginLocation are acceptable for a new plugin
