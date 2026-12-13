# SequenceValidator.SequenceValidatorSubsystem

Script access to the Sequence Validator rules, which check sequences for common authoring mistakes such as
duplicate keys, sections a frame or two off notable times, sections on sub-frames, and missing assets or bindings.

Call via `call_tool` with `toolset_name="SequenceValidator.SequenceValidatorSubsystem"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SequenceValidator.SequenceValidatorSubsystem.<ToolName>", ...]`, several tools per call.

- `GetValidationRules()`
  List the validation rules registered with the Sequence Validator
- `ValidateSequence(sequence: ref<MovieSceneSequence>, ruleNames: [string])`
  Run validation rules on Sequence and its subsequences, as the Sequence Validator window does...
