# EditorToolset.UndoHistoryToolset

Tools for inspecting the Unreal Editor's undo history (the same queue shown in the Undo History
panel). Use these to see what recently changed and exactly which objects and properties each edit
touched, e.g. to ground "what did my last edits do?" questions.

Call via `call_tool` with `toolset_name="EditorToolset.UndoHistoryToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.UndoHistoryToolset.<ToolName>", ...]`, several tools per call.

- `GetRecentTransactions(count?: int = 15, offset?: int = 0)`
  Returns transactions from the undo history, newest first
- `GetTransactionDetails(transactionId: string, maxObjects?: int = 25)`
  Returns detailed information about a single transaction
- `GetTransactionRecencyIndex(transactionId: string)`
  Returns how far back a transaction is in the undo history, counted newest-first: 0 is the most...
- `SearchTransactions(query: string, count?: int = 15, offset?: int = 0)`
  Searches the undo history by transaction label using a fuzzy (edit-distance) match, closest...
