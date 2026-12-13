# SequencerScripting.MovieSceneBindingTagExtensions

Extension methods for reading and writing Sequencer binding tags.

Binding tags are name-based labels attached to object bindings in a
Sequence. They are authored interactively via RMB -> Expose on a binding
in the Sequencer editor, and queried at runtime via
UMovieSceneSequence::FindBindingByTag. These extensions expose the
authoring operations that are otherwise only available through the
editor UI.
Null sequences, empty tag names, and inaccessible assets raise script
errors. Binding proxies address IDs in their sequence's root space.

Call via `call_tool` with `toolset_name="SequencerScripting.MovieSceneBindingTagExtensions"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SequencerScripting.MovieSceneBindingTagExtensions.<ToolName>", ...]`, several tools per call.

- `GetAllBindingTags(sequence: ref<MovieSceneSequence>)`
  Get every tag name registered on the sequence's MovieScene
- `GetBindingTags(binding: MovieSceneBindingProxy)`
  Get every tag currently attached to this specific binding
- `RemoveBindingTag(sequence: ref<MovieSceneSequence>, tagName: string)`
  Remove a tag entirely from the sequence. Clears the tag from every binding that had it, and...
- `TagBinding(binding: MovieSceneBindingProxy, tagName: string)`
  Attach a tag to the given binding. If the tag name has not been seen before, it is registered...
- `UntagBinding(binding: MovieSceneBindingProxy, tagName: string)`
  Remove a tag from the given binding. Removing its last association also unregisters the tag...
