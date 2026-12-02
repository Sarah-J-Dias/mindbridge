# agents/ — Safety-first RAG pipeline

| File | Responsibility |
| --- | --- |
| `safety.py` | Runs first on every message. Layer 1 checks `safety/crisis_keywords.txt`; layer 2 asks Claude to screen for indirect crisis language (skipped without an API key). If either fires, it returns the fixed `safety/crisis_message.md`. |
| `pipeline.py` | Routes the message to one of five catalogs, retrieves passages from that Chroma collection, and asks Claude for a grounded answer (or returns the passages if no key is set). |

`respond(message)` returns a dict with `route`, `answer`, and `sources` (plus `dashboard` content for the Streamlit UI).

Run from the repository root:

```bash
python agents/safety.py      # safety self-test (adds LLM cases when a key is set)
python agents/pipeline.py    # one sample question per route
```
