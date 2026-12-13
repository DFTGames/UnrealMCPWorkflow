# WorldConditionsToolset.WorldConditionTools

Inspect WorldCondition (FWorldConditionQueryDefinition, FWorldConditionBase) structs.

Call via `call_tool` with `toolset_name="WorldConditionsToolset.WorldConditionTools"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["WorldConditionsToolset.WorldConditionTools.<ToolName>", ...]`, several tools per call.

- `GetConditionDescription(condition: FInstancedStruct)`
  Returns a human-readable description of a single world condition. The condition must be passed...
- `GetQueryDescription(queryDefinition: WorldConditionQueryDefinition)`
  Returns a human-readable description of a world condition query
