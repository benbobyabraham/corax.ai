from letta import define_action

@define_action
def log_note(input, memory):
    text = input.get("text")
    memory.store(text, metadata={"type": "note"})
    return f"Got it. Saved your note: {text}"
