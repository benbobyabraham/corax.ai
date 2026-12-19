from letta import define_action

@define_action
def recall_note(input, memory):
    query = input.get("query")
    results = memory.search(query)
    if not results:
        return "No relevant notes found."
    return "Found:\n" + "\n".join([r["text"] for r in results])
