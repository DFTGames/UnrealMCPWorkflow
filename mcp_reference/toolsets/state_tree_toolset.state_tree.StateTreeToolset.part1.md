# state_tree_toolset.state_tree.StateTreeToolset

Inspect and edit StateTree (ST) assets via the existing engine K2 API.

Call via `call_tool` with `toolset_name="state_tree_toolset.state_tree.StateTreeToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["state_tree_toolset.state_tree.StateTreeToolset.<ToolName>", ...]`, several tools per call.

- `add_blueprint_consideration(state_tree: ref<StateTree>, state: ref<StateTreeState>, consideration_class: ref<Class>)`
  Adds a Blueprint-based utility consideration to a state. Returns the new node's ID
- `add_blueprint_enter_condition(state_tree: ref<StateTree>, state: ref<StateTreeState>, condition_class: ref<Class>)`
  Adds a Blueprint-based enter condition to a state. Returns the new node's ID
- `add_blueprint_evaluator(state_tree: ref<StateTree>, evaluator_class: ref<Class>)`
  Adds a Blueprint-based evaluator to the asset. Returns the new node's ID
- `add_blueprint_global_task(state_tree: ref<StateTree>, task_class: ref<Class>)`
  Adds a Blueprint-based global task to the asset. Returns the new node's ID
- `add_blueprint_task(state_tree: ref<StateTree>, state: ref<StateTreeState>, task_class: ref<Class>)`
  Adds a Blueprint-based task to a state. Returns the new node's ID
- `add_child_state(state_tree: ref<StateTree>, parent: ref<StateTreeState>, name: string, state_type?: EStateTreeStateType = "State")`
  Adds a new child state under the given parent state
- `add_consideration(state_tree: ref<StateTree>, state: ref<StateTreeState>, consideration_struct: ref<ScriptStruct>)`
  Adds a struct-based utility consideration to a state. Returns the new node's ID
- `add_enter_condition(state_tree: ref<StateTree>, state: ref<StateTreeState>, condition_struct: ref<ScriptStruct>)`
  Adds a struct-based enter condition to a state. Returns the new node's ID
- `add_evaluator(state_tree: ref<StateTree>, evaluator_struct: ref<ScriptStruct>)`
  Adds a struct-based evaluator to the asset. Returns the new node's ID
- `add_global_task(state_tree: ref<StateTree>, task_struct: ref<ScriptStruct>)`
  Adds a struct-based global task to the asset. Returns the new node's ID
- `add_sub_tree(state_tree: ref<StateTree>, name: string, state_type?: EStateTreeStateType = "State")`
  Adds a new top-level subtree to the asset
- `add_task(state_tree: ref<StateTree>, state: ref<StateTreeState>, task_struct: ref<ScriptStruct>)`
  Adds a struct-based task to a state. Returns the new node's ID
- `compile(state_tree: ref<StateTree>)`
  Compiles a StateTree. Returns whether it succeeded and the compiler's messages
- `get_all_states(state_tree: ref<StateTree>)`
  Returns every state in the tree (root + descendants), in hierarchy order
- `get_children(state: ref<StateTreeState>)`
  Returns the immediate child states of a state
- `get_considerations(state: ref<StateTreeState>)`
  Returns the utility considerations on a state
- `get_editor_data(state_tree: ref<StateTree>)`
  Returns the editor data for the asset
- `get_enter_conditions(state: ref<StateTreeState>)`
  Returns the enter conditions on a state
- `get_evaluators(state_tree: ref<StateTree>)`
  Returns the global evaluators
- `get_extension(state_tree: ref<StateTree>, extension_class: ref<Class>)`
  Returns the first editor-data extension of the requested type, or None
- `get_global_tasks(state_tree: ref<StateTree>)`
  Returns the global tasks (running across all states)
- `get_node_description(state_tree: ref<StateTree>, node: StateTreeEditorNode)`
  Returns a human-readable description of an editor node
- `get_node_execution_runtime_data(state_tree: ref<StateTree>, node_id: string)`
  Returns the node's Execution Runtime struct (per-execution scratch data)
- `get_node_execution_runtime_object(state_tree: ref<StateTree>, node_id: string)`
  Returns the node's Execution Runtime UObject
- `get_node_instance_data(state_tree: ref<StateTree>, node_id: string)`
  Returns the node's Instance struct (per-state-tree-instance data, struct-typed)
- `get_node_instance_object(state_tree: ref<StateTree>, node_id: string)`
  Returns the node's Instance UObject (per-state-tree-instance data, UObject-typed)
- `get_node_template_data(state_tree: ref<StateTree>, node_id: string)`
  Returns the node's Template struct (the type-defining, shared data)
- `get_root_states(state_tree: ref<StateTree>)`
  Returns the top-level (root) states of the asset
- `get_tasks(state: ref<StateTreeState>)`
  Returns the tasks on a state
- `get_transitions(state: ref<StateTreeState>)`
  Returns the outgoing transitions on a state
