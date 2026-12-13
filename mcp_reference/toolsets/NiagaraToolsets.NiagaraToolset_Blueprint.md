# NiagaraToolsets.NiagaraToolset_Blueprint

Niagara Toolset for Niagara and Blueprint integration.

Provides utilities for creating Blueprint wrappers around Niagara Systems,
making it easier to expose Niagara effects as reusable Blueprint actors.

Use this toolset when you need to create Blueprint-based FX actors from Niagara systems.

Call via `call_tool` with `toolset_name="NiagaraToolsets.NiagaraToolset_Blueprint"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["NiagaraToolsets.NiagaraToolset_Blueprint.<ToolName>", ...]`, several tools per call.

- `ConstructNiagaraBPWrapperFromComponent(newAssetPath: string, component: ref<NiagaraComponent>, parentClass: ref<Object>)`
  Creates a Blueprint actor wrapper from a Niagara Component. This generates a new Blueprint...
- `ConstructNiagaraBPWrapperFromSystem(newAssetPath: string, system: ref<NiagaraSystem>, parentClass: ref<Object>)`
  Creates a Blueprint actor wrapper around a Niagara System. This generates a new Blueprint...
