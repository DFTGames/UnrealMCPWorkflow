# EaseCurveTool.EaseCurveToolSubsystem

Scripting entry points of the Ease Curve Tool. Each acts on the keys selected in the open Sequencer focused on a sequence,
through the tool instance that Sequencer has, so a Curve Editor selection takes priority over a Sequencer selection as it
does for the tool's own widgets. A sequence that more than one open Sequencer is focused on is refused as ambiguous, and so
is one whose display rate or tick resolution is not positive, a selected channel or section that is no longer in the
sequence, a selected float or double key that is no longer in its channel, and a selection that could not be read in full,
which the widgets act on as far as it was read. As the tool's own commands do, an ease leaves the selected key and the next
one cubic, broken and weighted on both sides, so a cubic segment before the selected key or after the next can change shape
where those keys were not already in that form.

Call via `call_tool` with `toolset_name="EaseCurveTool.EaseCurveToolSubsystem"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EaseCurveTool.EaseCurveToolSubsystem.<ToolName>", ...]`, several tools per call.

- `ApplyPresetToSelectedKeys(sequence: ref<MovieSceneSequence>, library: ref<EaseCurveLibrary>, category: string, name: string, operation?: EEaseCurveToolOperation = "InOut")`
  Eases each selected key toward the key after it with the preset Library holds under Category...
- `ApplyTangentsToSelectedKeys(sequence: ref<MovieSceneSequence>, tangents: EaseCurveTangents, operation?: EEaseCurveToolOperation = "InOut")`
  Eases each selected key toward the key after it with Tangents, which describe the ease...
- `GetSelectedKeyError(sequence: ref<MovieSceneSequence>)`
  What keeps the selected keys from showing an ease, or None. LastKey stops an apply, and the...
- `GetSelectedKeyTangents(sequence: ref<MovieSceneSequence>)`
  The average ease of the selected keys toward the keys after them, normalized to run from (0...
