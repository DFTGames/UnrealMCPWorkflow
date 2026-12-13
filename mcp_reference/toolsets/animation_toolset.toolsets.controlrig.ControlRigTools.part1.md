# animation_toolset.toolsets.controlrig.ControlRigTools

Tools for creating and editing Control Rig assets, including hierarchy
management, graph operations, and node/pin manipulation.

Call via `call_tool` with `toolset_name="animation_toolset.toolsets.controlrig.ControlRigTools"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["animation_toolset.toolsets.controlrig.ControlRigTools.<ToolName>", ...]`, several tools per call.

- `add_backward_solve_graph(control_rig: ref<ControlRigBlueprint>, name?: string = null)`
  Create a backward solve graph with InverseExecution event
- `add_bone(control_rig: ref<ControlRigBlueprint>, name: string, parent?: RigElementKey = null, transform?: object = null)`
  Add a bone to the Control Rig hierarchy
- `add_control(control_rig: ref<ControlRigBlueprint>, name: string, parent?: RigElementKey = null, settings?: RigControlSettings = null)`
  Add a control to the hierarchy
- `add_element(control_rig: ref<ControlRigBlueprint>, name: string, element_type: string, parent?: RigElementKey = null, transform?: object = null)`
  Add a bone or null element to the Control Rig hierarchy
- `add_event_graph(control_rig: ref<ControlRigBlueprint>, event_type: EventType, name?: string = null)`
  Create a new graph with the specified event type
- `add_event_node(control_rig: ref<ControlRigBlueprint>, graph: ref<RigVMGraph>, event_type: EventType, position?: Vector2D = null)`
  Add an event node to the graph
- `add_graph(control_rig: ref<ControlRigBlueprint>, name: string)`
  Create a new empty graph in the Control Rig
- `add_interaction_graph(control_rig: ref<ControlRigBlueprint>, name?: string = null)`
  Create an interaction graph with InteractionExecution event
- `add_null(control_rig: ref<ControlRigBlueprint>, name: string, parent?: RigElementKey = null, transform?: object = null)`
  Add a null (locator) to the Control Rig hierarchy
- `add_variable(control_rig: ref<ControlRigBlueprint>, name: string, type_path: string, is_public?: bool = true, is_read_only?: bool = false, default_value?: string = "")`
  Add a member variable to the Control Rig
- `add_variable_node(control_rig: ref<ControlRigBlueprint>, graph: ref<RigVMGraph>, variable_name: string, is_getter?: bool = true, position?: Vector2D = null)`
  Create a variable getter or setter node...
- `change_variable_type(control_rig: ref<ControlRigBlueprint>, name: string, new_type: string)`
  Change the type of an existing variable
- `connect_pins(control_rig: ref<ControlRigBlueprint>, graph: ref<RigVMGraph>, source_pin: ref<RigVMPin>, target_pin: ref<RigVMPin>)`
  Connect two pins together
- `create(path: string)`
  Creates a new Control Rig at the given location
- `create_node(control_rig: ref<ControlRigBlueprint>, graph: ref<RigVMGraph>, node_type: string, position?: Vector2D = null, node_name?: string = "")`
  Create a new RigUnit node in the graph
- `delete_node(control_rig: ref<ControlRigBlueprint>, graph: ref<RigVMGraph>, node: ref<RigVMNode>)`
  Delete a node from the graph
- `disconnect_pins(control_rig: ref<ControlRigBlueprint>, graph: ref<RigVMGraph>, source_pin: ref<RigVMPin>, target_pin: ref<RigVMPin>)`
  Disconnect two pins
- `get_all_bones(control_rig: ref<ControlRigBlueprint>)`
  Get all bones in the Control Rig hierarchy
- `get_all_controls(control_rig: ref<ControlRigBlueprint>)`
  Get all controls in the Control Rig hierarchy
- `get_all_nulls(control_rig: ref<ControlRigBlueprint>)`
  Get all nulls (locators) in the Control Rig hierarchy
- `get_backward_solve_graph(control_rig: ref<ControlRigBlueprint>)`
  Get the backward solve graph...
- `get_children(control_rig: ref<ControlRigBlueprint>, item: RigElementKey, recursive?: bool = false)`
  Get children of a hierarchy element
- `get_connected_pins(control_rig: ref<ControlRigBlueprint>, pin: ref<RigVMPin>)`
  Get all pins connected to this pin
- `get_elements(control_rig: ref<ControlRigBlueprint>, element_type?: ERigElementType = null)`
  Get hierarchy elements of the specified type
- `get_event_graph(control_rig: ref<ControlRigBlueprint>, event_type: EventType)`
  Get a graph containing the specified event type
- `get_forward_solve_graph(control_rig: ref<ControlRigBlueprint>)`
  Get the forward solve graph (main execution graph)...
- `get_global_transform(control_rig: ref<ControlRigBlueprint>, item: RigElementKey, initial?: bool = false)`
  Get global transform of a hierarchy element
- `get_graph(control_rig: ref<ControlRigBlueprint>, graph_name: string)`
  Get a specific graph from the Control Rig by name
