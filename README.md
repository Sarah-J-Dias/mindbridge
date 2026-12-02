# MindBridge — Agentic RAG for Mental Health

> **Educational prototype. Not a substitute for professional care.**
> If you or someone you know is in crisis, call or text **988** (Suicide & Crisis Lifeline) or call **911** for immediate danger.

MindBridge answers general mental health questions for college students using only a curated library of trusted public sources (NIMH, CDC, WHO, SAMHSA, NAMI, MedlinePlus). It cites every answer, points students to real support resources, and **checks every message for crisis risk before anything else runs**.

Built by a UCLA NSDC student team in five weeks and presented at the **NSDC Fall 2026 Project Showcase (December 1, 2026)**.

---

## How it works

```
Student message
      │
      ▼
 Safety agent (2 layers)
   1. keyword check  ─┐
   2. Claude screener ┴─ either fires ──► Fixed crisis response (988, 911, UCLA CAPS)
      │ safe
      ▼
 Router ──► generalinfo | conditions_and_signs | resources | quotes | wellness
      │
      ▼
 Retrieval from that route's Chroma collection
      │
      ▼
 Grounded answer (Claude, or the retrieved passages if no API key)
      │
      ▼
 Streamlit dashboard: answer + expandable sources + disclaimer
```

- **Safety first.** `agents/safety.py` runs a keyword check against `safety/crisis_keywords.txt`, then asks Claude to screen for indirect crisis language. If either fires, the student sees the fixed, human-reviewed `safety/crisis_message.md`. The model never writes crisis text.
- **Grounded answers.** Each route has its own vector collection, and answers are generated only from retrieved passages, with sources shown under every reply.
- **Works without a key.** With no `ANTHROPIC_API_KEY`, only the keyword check runs and answers are built straight from the retrieved passages.

## Repo map

| Folder | What lives here |
| --- | --- |
| [`agents/`](agents/) | Safety agent and the router + grounded-answer pipeline |
| [`data/`](data/) | Source catalogs (CSV), raw source text, and scripts to populate and reconcile them |
| [`retrieval/`](retrieval/) | Builds the five Chroma collections from `data/` |
| [`safety/`](safety/) | Crisis keywords, crisis message, disclaimer, "never do" rules |
| [`interface/`](interface/) | Streamlit dashboard (`streamlit.py`) |
| [`eval/`](eval/) | Test questions, red-team crisis prompts, and the scoring rubric |
| [`tests/`](tests/) | Unit tests for the safety check, pipeline, and app |

## Quick start

Requires Python 3.10+.

```bash
git clone https://github.com/Sarah-J-Dias/mindbridge.git
cd mindbridge
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # optional: add your own Anthropic API key
```

Build the vector database once (the first run downloads the `all-MiniLM-L6-v2` embedding model), run the tests, and launch the app:

```bash
python retrieval/build_index.py
python -m unittest discover -s tests -v
streamlit run interface/streamlit.py
```

Quick checks without the UI:

```bash
python agents/safety.py      # safety self-test
python agents/pipeline.py    # runs one question per route
```

## Configuration

Settings live in `.env` (copied from `.env.example`). The app loads it from the repo root at startup, and its values override environment variables with the same name. Restart Streamlit after editing it.

| Variable | Default | What it does |
| --- | --- | --- |
| `ANTHROPIC_API_KEY` | — | Turns on the Claude safety screener and generated answers |
| `LLM_MODEL` | `claude-haiku-5-5` | Model used for screening and answers |
| `MINDBRIDGE_PRELOAD_EMBEDDINGS` | `false` | Load the embedding model at startup instead of on the first search |
| `MINDBRIDGE_LOG_MODEL_RESPONSES` | `false` | Append raw model responses to `logs/model_responses.jsonl` for debugging. **These can contain sensitive details**; `logs/` is gitignored |

**About the index:** it is stored in `chroma_db/`, which is gitignored. Re-running `build_index.py` only rebuilds catalogs whose data or settings changed; add `--force` to rebuild everything. For a deployment that already has an index, `python retrieval/build_index.py --download-model` caches the embedding model ahead of time.

Streamlit's file watcher is turned off (in `.streamlit/config.toml`) to avoid an optional `torchvision` warning, so restart the app after editing code.

## Safety rules

1. The safety check always runs first.
2. Over-flag, never under-flag.
3. Answers come only from the curated library, with citations.
4. No diagnosis, no medication advice.
5. No real personal data. Test questions are written by the team, and chats are not saved.

Full rules: [`safety/README.md`](safety/README.md) and [`safety/never_do.md`](safety/never_do.md).

## Team

| Name | Main contributions |
| --- | --- |
| Sarah | Project lead; safety agent, Claude crisis screener, resource verification |
| Andy | RAG pipeline, retrieval and indexing, data scripts, tests |
| Fiona | Streamlit dashboard, crisis keywords and safety rules |
| Charlene | Support resources, wellness catalog, red-team crisis prompts |
| Hurmoni | Test questions, crisis keywords, red-team crisis prompts |
| Nhi | Evaluation rubric and test questions |
| Siddharth | Early test questions |

See [CONTRIBUTING.md](CONTRIBUTING.md) to make a change.
