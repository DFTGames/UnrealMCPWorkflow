# NiagaraToolsets.NiagaraToolset_Component

Niagara Toolset for Niagara Component operations.

Use this toolset when working with:
- Niagara Components on actors
- Runtime Niagara system manipulation
- User variable overrides on component instances
- FX-related operations in levels or blueprints

This is the primary toolset for runtime Niagara operations.

Call via `call_tool` with `toolset_name="NiagaraToolsets.NiagaraToolset_Component"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["NiagaraToolsets.NiagaraToolset_Component.<ToolName>", ...]`, several tools per call.

- `GetUserVariables(component: ref<NiagaraComponent>)`
  Returns all user variable values currently set on the component. This retrieves the current...
- `GetVariable(component: ref<NiagaraComponent>, var: NiagaraExt_Variable)`
  Gets the current value of a specific user variable on the component. This retrieves the...
- `SetSystem(niagaraComponent: ref<NiagaraComponent>, system: ref<NiagaraSystem>, bResetExistingOverrideParameters: bool)`
  Sets the Niagara System for a component. Use this instead of setting the Asset property...
- `SetVariable(component: ref<NiagaraComponent>, variable: NiagaraExt_VariableInst)`
  Sets the value of a user variable on the component. This overrides the default value of a...
