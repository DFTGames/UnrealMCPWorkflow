# GameFeaturesToolset.GameFeaturesToolset

Provides tools for inspecting Game Feature Plugins, driving them through their lifecycle of
load, activate, deactivate and unload, and editing their descriptor metadata.

Call via `call_tool` with `toolset_name="GameFeaturesToolset.GameFeaturesToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["GameFeaturesToolset.GameFeaturesToolset.<ToolName>", ...]`, several tools per call.

- `GetConfiguredAdditionalMetadataKeys()`
  Lists the additional metadata keys the GameFeatures subsystem is configured to read from each...
- `GetGameFeaturePluginDetails(pluginName: string)`
  Reads the editable metadata on a Game Feature Plugin's .uplugin descriptor. Returns the...
- `GetGameFeatureState(pluginName: string)`
  Gets the current state of a Game Feature Plugin
- `IsGameFeatureActive(pluginName: string)`
  Checks whether a Game Feature Plugin is active. Raises an error if the subsystem is...
- `IsGameFeaturePlugin(pluginName: string)`
  Return whether or not a plugin is a Game Feature Plugin. Will error if no plugin of this name...
- `ListDiscoveredGameFeaturePlugins()`
  Lists all discovered Game Feature Plugins sorted by name. This includes disabled plugins and...
- `ListEnabledGameFeaturePlugins()`
  Lists enabled Game Feature Plugins that the Game Features system has registered, sorted by...
- `RemoveGameFeaturePluginMetadataValue(pluginName: string, key: string)`
  Removes one of the configured additional metadata keys from the GFP's .uplugin. After removal...
- `RequestActivateGameFeature(pluginName: string)`
  Requests activation of a Game Feature Plugin, loading it first if it is not already loaded
- `RequestDeactivateGameFeature(pluginName: string)`
  Requests deactivation of a Game Feature Plugin, which leaves it loaded
- `RequestLoadGameFeature(pluginName: string)`
  Requests load of a Game Feature Plugin without activating it. Use RequestActivateGameFeature...
- `RequestUnloadGameFeature(pluginName: string, bKeepRegistered?: bool = false)`
  Requests unload of a Game Feature Plugin, taking it out of the Loaded state
- `SetGameFeaturePluginBuiltInAutoState(pluginName: string, newState: EPluginToolsetGFPAutoState)`
  Sets the BuiltInInitialFeatureState on the GFP's .uplugin descriptor and writes the descriptor...
- `SetGameFeaturePluginMetadataValue(pluginName: string, key: string, jsonValueLiteral: string)`
  Writes a value for one of the configured additional metadata keys to the GFP's .uplugin...
