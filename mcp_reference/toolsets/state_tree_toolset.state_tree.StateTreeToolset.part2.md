# state_tree_toolset.state_tree.StateTreeToolset (part 2 of 2)

- `mark_as_modified(state_tree: ref<StateTree>)`
  Marks the asset as dirty so a recompile and UI refresh happen on the next tick...
- `move_child_state(state_tree: ref<StateTree>, parent: ref<StateTreeState>, child: ref<StateTreeState>, index: int)`
  Moves a child state to a specific index in its parent's children list
- `move_consideration(state_tree: ref<StateTree>, state: ref<StateTreeState>, consideration_id: string, index: int)`
  Moves a consideration to a specific index in the state's consideration list
- `move_enter_condition(state_tree: ref<StateTree>, state: ref<StateTreeState>, condition_id: string, index: int)`
  Moves an enter condition to a specific index in the state's enter-condition list
- `move_evaluator(state_tree: ref<StateTree>, evaluator_id: string, index: int)`
  Moves an evaluator to a specific index in the asset's evaluator list
- `move_global_task(state_tree: ref<StateTree>, task_id: string, index: int)`
  Moves a global task to a specific index in the asset's global-task list
- `move_sub_tree(state_tree: ref<StateTree>, sub_tree: ref<StateTreeState>, index: int)`
  Moves an existing subtree to a specific index in the subtree list
- `move_task(state_tree: ref<StateTree>, state: ref<StateTreeState>, task_id: string, index: int)`
  Moves a task to a specific index in the state's task list
- `remove_child_state(state_tree: ref<StateTree>, parent: ref<StateTreeState>, child: ref<StateTreeState>)`
  Removes a child state from its parent
- `remove_consideration(state_tree: ref<StateTree>, state: ref<StateTreeState>, consideration_id: string)`
  Removes a consideration from a state by ID
- `remove_enter_condition(state_tree: ref<StateTree>, state: ref<StateTreeState>, condition_id: string)`
  Removes an enter condition from a state by ID
- `remove_evaluator(state_tree: ref<StateTree>, evaluator_id: string)`
  Removes an evaluator by ID
- `remove_global_task(state_tree: ref<StateTree>, task_id: string)`
  Removes a global task by ID
- `remove_sub_tree(state_tree: ref<StateTree>, sub_tree: ref<StateTreeState>)`
  Removes a subtree from the asset
- `remove_task(state_tree: ref<StateTree>, state: ref<StateTreeState>, task_id: string)`
  Removes a task from a state by ID
- `request_ui_refresh(state_tree: ref<StateTree>)`
  Requests a full refresh of the open StateTree editor (no-op if no editor is open)
- `set_node_execution_runtime_data(state_tree: ref<StateTree>, node_id: string, runtime_data: FInstancedStruct)`
  Sets the node's Execution Runtime struct. The struct types must match
- `set_node_instance_data(state_tree: ref<StateTree>, node_id: string, instance_data: FInstancedStruct)`
  Sets the node's Instance struct. The struct types must match
- `set_node_template_data(state_tree: ref<StateTree>, node_id: string, node_data: FInstancedStruct)`
  Sets the node's Template struct. The struct types must match
