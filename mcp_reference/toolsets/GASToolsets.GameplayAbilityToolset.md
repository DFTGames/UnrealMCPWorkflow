# GASToolsets.GameplayAbilityToolset

Provides tools for creating Gameplay Ability Blueprints.

Call via `call_tool` with `toolset_name="GASToolsets.GameplayAbilityToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["GASToolsets.GameplayAbilityToolset.<ToolName>", ...]`, several tools per call.

- `CreateGameplayAbility(folderPath: string, assetName: string, parentClass: ref<Object>)`
  Creates a new Gameplay Ability Blueprint asset, the same as the Content Browser's Gameplay...
