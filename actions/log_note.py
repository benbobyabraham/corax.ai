from letta import define_action

@define_action
def log_note(input, memory):
    note = input.get("text")
    memory.store(note, metadata={"source": "voice"})
    return f"Note saved: '{note}'"
