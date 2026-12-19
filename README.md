# 🧠 Corax.ai — Voice-First AI Second Brain

Corax.ai is a voice-first "second brain": a personal assistant you talk to out loud that remembers what you tell it and gives it back when you ask. It is built around [Letta](https://github.com/letta-ai/letta) (formerly MemGPT), Claude, Qdrant and Vapi. The name nods to *Corvus corax*, the common raven, a bird known for its memory.

> ⚠️ **Project status: early scaffold.** The architecture and configuration are sketched out, but the full voice → agent → memory pipeline is not wired up yet. See [Current status](#-current-status) below.

---

## 💡 How it works

1. **You speak** to Corax through a phone call or voice widget: *"Remind me that the landlord said the boiler gets fixed on Thursday."*
2. **It understands** the request using Claude and decides that this is a note to save.
3. **It stores the note** in Qdrant as an *embedding*, a numeric fingerprint of the note's meaning, alongside the original text.
4. **Later you ask** something vague, like *"What did the landlord say about heating?"* Corax finds the boiler note **by meaning**, even though "boiler" was never said the second time.
5. **It answers out loud** with what it found.

---

## 🚀 Features

- 🎙️ **Voice interface** via [Vapi](https://vapi.ai)
- 🧠 **Long-term semantic memory** with [Qdrant](https://qdrant.tech)
- 🤖 **Claude** for natural language understanding
- 🔁 Persistent recall of notes, reminders and ideas
- ⚡ Pluggable actions such as `log_note` and `recall_note`

---

## 🧩 Architecture

| Layer | Tool | Role |
|---|---|---|
| **Voice** | Vapi | Hosted voice-agent platform. Handles speech-to-text and text-to-speech, then sends the transcribed request to a `/message` webhook. |
| **Agent runtime** | Letta | Framework for agents with long-term memory. Runs the conversation loop, holds the agent's persona and decides when to call tools. |
| **Reasoning** | Claude (Anthropic API) | Interprets each request and chooses an action: save a note, look one up, or reply. |
| **Long-term memory** | Qdrant + sentence-transformers | Stores notes as 384-dimension vectors from the `all-MiniLM-L6-v2` model and retrieves them by cosine similarity. |

### Actions

- **`log_note`** takes the spoken text, stores it with metadata (e.g. `source: voice`) and confirms: *"Note saved: '…'"*.
- **`recall_note`** takes a search query, finds the closest matching notes and reads them back, or replies *"No relevant notes found."*

### Agent persona

Defined in `agent.af`:

> *You are Corax, a memory-augmented voice assistant. You summarize, store, and recall user thoughts.*

---

## 📁 Project structure

```bash
corax.ai/
├── agent.af                  # Agent definition: name, persona, model, memory provider, actions
├── letta.config.json         # Runtime config: Qdrant collection (corax_notes), env vars
├── actions/
│   ├── log_note.py           # Save a note to memory
│   └── recall_note.py        # Search memory and return matching notes
├── memory/
│   └── qdrant_client.py      # Qdrant connection, embedding, store() and search()
├── tests/
│   └── test_memory.py        # Tests for the memory layer
├── .github/workflows/ci.yml  # CI: starts Qdrant, installs deps, runs pytest
└── requirements.txt
```

| File | Purpose |
|---|---|
| `agent.af` | The agent definition: name, persona, model, memory provider `qdrant` and the two actions. |
| `letta.config.json` | Names the Qdrant collection `corax_notes` and reads `ANTHROPIC_API_KEY` from the environment. |
| `actions/*.py` | The two agent tools. Each receives the request input and a `memory` object. |
| `memory/qdrant_client.py` | Connects to Qdrant at `localhost:6333`, creates the collection if missing, embeds text and provides `store()` / `search()`. |
| `tests/test_memory.py` | Checks storing and searching, searching with no matches, and that metadata survives a round trip. |
| `.github/workflows/ci.yml` | GitHub Actions pipeline with a Qdrant service container. The deploy job is currently a placeholder. |

---

## 📦 Installation

Python 3.11 is recommended (`sentence-transformers` and PyTorch may not support the newest Python releases yet).

### 1. Clone the repo
```bash
git clone https://github.com/benbobyabraham/corax.ai.git
cd corax.ai
```

### 2. Install dependencies
```bash
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Set up `.env`
```env
ANTHROPIC_API_KEY=your_anthropic_api_key
QDRANT_API_KEY=your_qdrant_key   # only needed for Qdrant Cloud
```

### 4. Set up Qdrant

**Option 1: run locally**
```bash
docker run -p 6333:6333 qdrant/qdrant
```

**Option 2: Qdrant Cloud.** Update the URL in `memory/qdrant_client.py`.

### 5. Run the memory tests
```bash
python -m pytest tests/
```

---

## 🗣️ Connecting Vapi (planned)

1. Sign up at [Vapi](https://vapi.ai).
2. Point your assistant's webhook at the running `/message` endpoint.
3. Talk to Corax with your voice.

---

## 🚧 Current status

Corax is an early scaffold. What exists and what is still missing:

- **Memory layer** (`memory/qdrant_client.py`): implemented, but needs updating for current `qdrant-client` releases. Points must be sent as `PointStruct` objects, `client.search` has been replaced by `client.query_points`, and point IDs should be stable UUIDs instead of `hash(text)`.
- **Actions**: written against a `define_action` decorator that Letta does not provide, and not yet connected to the memory layer.
- **Agent config**: `agent.af` uses a YAML-style format. Letta's Agent File format is JSON, so the definition needs converting before Letta can load it.
- **Server**: no `/message` endpoint exists yet. FastAPI and uvicorn are listed in `requirements.txt` for this.
- **Voice**: Vapi integration is not implemented.

---

## 📌 Roadmap

- [ ] Update the memory layer to the current Qdrant client API
- [ ] Port the agent and actions to Letta's current tool and Agent File APIs
- [ ] Add a FastAPI `/message` endpoint for Vapi
- [ ] Add a React/Vercel frontend for viewing notes
- [ ] Add more actions (reminders, tagging, summarisation)
- [ ] Add a voice agent testing script
- [ ] Set up GitHub Actions deployment

---

## ✨ Credits

Built with:
- [Letta (MemGPT)](https://github.com/letta-ai/letta)
- [Claude](https://anthropic.com)
- [Qdrant](https://qdrant.tech)
- [Vapi](https://vapi.ai)

## 🪪 License

MIT
