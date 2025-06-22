from letta import define_action

@define_action
def recall_note(input, memory):
    query = input.get("query")
    results = memory.search(query)
    if results:
        return f"Here's what I found:\n" + "\n".join(r["text"] for r in results)
    return "No matching notes found."
