# EditorToolset.CurveAtlasToolset

Creates and edits curve atlas assets and the linear color gradients they contain. An atlas bakes
each of its gradients into one row of a lookup texture that materials sample with a Curve Atlas
Row Parameter node, and re-bakes that row whenever the gradient changes. Gradients are edited as
color stops and alpha stops, mirroring the gradient editor, or as raw curve keys when a gradient's
curves cannot be expressed as stops.

Call via `call_tool` with `toolset_name="EditorToolset.CurveAtlasToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.CurveAtlasToolset.<ToolName>", ...]`, several tools per call.

- `AddGradient(atlas: ref<CurveLinearColorAtlas>, gradient: ref<CurveLinearColor>)`
  Appends a gradient to an atlas as a new final row
- `CreateAtlas(folderPath: string, assetName: string, textureSize?: int = 64)`
  Creates a new curve atlas asset containing no gradients
- `CreateGradient(folderPath: string, assetName: string)`
  Creates a new linear color gradient asset, seeded with an opaque black-to-white ramp
- `GetAlphaStops(gradient: ref<CurveLinearColor>)`
  Returns the alpha stops of a gradient in time order. Only keys with derived tangents form...
- `GetChannelKeys(gradient: ref<CurveLinearColor>, channel: EColorCurveChannel)`
  Returns the raw keys of one channel of a gradient, including tangents
- `GetColorStops(gradient: ref<CurveLinearColor>)`
  Returns the color stops of a gradient in time order. Only gradients whose red, green and blue...
- `GetGradients(atlas: ref<CurveLinearColorAtlas>)`
  Returns the gradients of an atlas in row order
- `RemoveGradient(atlas: ref<CurveLinearColorAtlas>, gradient: ref<CurveLinearColor>)`
  Removes a gradient from an atlas, shifting later rows up to fill the gap
- `SampleGradient(gradient: ref<CurveLinearColor>, time: float)`
  Evaluates a gradient with the asset's hue, saturation, brightness, vibrance and alpha-range...
- `SetAlphaStops(gradient: ref<CurveLinearColor>, stops: [AlphaGradientStop])`
  Replaces the alpha stops of a gradient, leaving its color keys untouched
- `SetChannelKeys(gradient: ref<CurveLinearColor>, channel: EColorCurveChannel, keys: [RichCurveKey])`
  Replaces the raw keys of one channel of a gradient, leaving the other channels untouched...
- `SetColorStops(gradient: ref<CurveLinearColor>, stops: [ColorGradientStop])`
  Replaces the color stops of a gradient, leaving its alpha keys untouched
- `SetGradients(atlas: ref<CurveLinearColorAtlas>, gradients: [ref<CurveLinearColor>])`
  Replaces the gradients of an atlas, rebuilding its texture once
