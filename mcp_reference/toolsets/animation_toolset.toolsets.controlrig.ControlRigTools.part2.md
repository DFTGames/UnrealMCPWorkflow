# animation_toolset.toolsets.controlrig.ControlRigTools (part 2 of 2)

- `get_interaction_graph(control_rig: ref<ControlRigBlueprint>)`
  Get the interaction graph...
- `get_local_transform(control_rig: ref<ControlRigBlueprint>, item: RigElementKey, initial?: bool = false)`
  Get local transform of a hierarchy element
- `get_node_position(control_rig: ref<ControlRigBlueprint>, node: ref<RigVMNode>)`
  Get the position of a node in the graph editor
- `get_parent(control_rig: ref<ControlRigBlueprint>, item: RigElementKey)`
  Get the parent of a hierarchy element
- `get_pin_value(control_rig: ref<ControlRigBlueprint>, pin: ref<RigVMPin>)`
  Get the default value of a pin
- `get_variable(control_rig: ref<ControlRigBlueprint>, name: string)`
  Get a specific variable by name
- `import_bones_from_asset(control_rig: ref<ControlRigBlueprint>, skeletal_mesh: ref<SkeletalMesh>)`
  Import bones from the given skeletal mesh to the Control Rig hierarchy
- `list_graphs(control_rig: ref<ControlRigBlueprint>)`
  List all graphs in the Control Rig
- `list_nodes(control_rig: ref<ControlRigBlueprint>, graph: ref<RigVMGraph>)`
  List all nodes in a graph
- `list_pins(control_rig: ref<ControlRigBlueprint>, node: ref<RigVMNode>)`
  List all pins on a node
- `list_variables(control_rig: ref<ControlRigBlueprint>)`
  List all member variables in the Control Rig
- `remove_variable(control_rig: ref<ControlRigBlueprint>, name: string)`
  Remove a member variable from the Control Rig
- `set_global_transform(control_rig: ref<ControlRigBlueprint>, item: RigElementKey, transform: object, initial?: bool = false)`
  Set global transform of a hierarchy element
- `set_local_transform(control_rig: ref<ControlRigBlueprint>, item: RigElementKey, transform: object, initial?: bool = false)`
  Set local transform of a hierarchy element
- `set_node_position(control_rig: ref<ControlRigBlueprint>, graph: ref<RigVMGraph>, node: ref<RigVMNode>, position: Vector2D)`
  Set the position of a node in the graph editor
- `set_pin_value(control_rig: ref<ControlRigBlueprint>, graph: ref<RigVMGraph>, pin: ref<RigVMPin>, value: string)`
  Set the default value of a pin
