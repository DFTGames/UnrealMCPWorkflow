# TemplateSequenceEditor.TemplateSequenceEditorSubsystem

Script access to template sequences and camera animation sequences, without needing them open in Sequencer.

Call via `call_tool` with `toolset_name="TemplateSequenceEditor.TemplateSequenceEditorSubsystem"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["TemplateSequenceEditor.TemplateSequenceEditorSubsystem.<ToolName>", ...]`, several tools per call.

- `GetBoundActorClass(templateSequence: ref<TemplateSequence>)`
  The actor class the sequence binds to, or None when the sequence has no root binding
- `SetBoundActorClass(templateSequence: ref<TemplateSequence>, actorClass: ref<Actor>)`
  Rebind the sequence to ActorClass by replacing its root spawnable, moving the tracks and...
