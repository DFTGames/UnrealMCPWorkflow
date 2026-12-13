# conversation_toolset.toolsets.conversation.ConversationTools

Inspect Conversation Graph (UConversationDatabase) dialogue assets.

Call via `call_tool` with `toolset_name="conversation_toolset.toolsets.conversation.ConversationTools"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["conversation_toolset.toolsets.conversation.ConversationTools.<ToolName>", ...]`, several tools per call.

- `get_all_nodes(conversation: ref<ConversationDatabase>)`
  Returns all reachable nodes in the conversation...
- `get_node_by_guid(conversation: ref<ConversationDatabase>, guid: string)`
  Returns a conversation node by its GUID
- `get_node_connections(node: ref<ConversationNodeWithLinks>)`
  Returns output connection GUIDs for a conversation node
- `get_node_guids(conversation: ref<ConversationDatabase>)`
  Returns GUIDs of all reachable nodes, in map iteration order...
- `get_sub_nodes(node: ref<ConversationTaskNode>)`
  Returns sub-nodes (requirements, choices) attached to a task node
- `list_entry_points(conversation: ref<ConversationDatabase>)`
  Returns entry points (FConversationEntryList structs)
- `list_speakers(conversation: ref<ConversationDatabase>)`
  Returns speaker/participant information
