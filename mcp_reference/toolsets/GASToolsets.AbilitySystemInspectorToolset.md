# GASToolsets.AbilitySystemInspectorToolset

Provides tools for inspecting the runtime state of an AbilitySystemComponent.

Call via `call_tool` with `toolset_name="GASToolsets.AbilitySystemInspectorToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["GASToolsets.AbilitySystemInspectorToolset.<ToolName>", ...]`, several tools per call.

- `GetActiveEffects(actor: ref<Actor>)`
  Returns all gameplay effects currently active on the actor's AbilitySystemComponent
- `GetActiveTags(actor: ref<Actor>)`
  Returns the gameplay tags currently owned by the actor's AbilitySystemComponent (includes...
- `GetAttributeValues(actor: ref<Actor>)`
  Returns the current base and modified values of all gameplay attributes on the actor's...
- `GetGrantedAbilities(actor: ref<Actor>)`
  Returns all abilities granted to the actor's AbilitySystemComponent
