# safety/ — Safety & ethics

These files are read by `agents/safety.py` and the answer pipeline. Editing them changes how the bot behaves, with no coding needed.

| File | What it is |
| --- | --- |
| `crisis_keywords.txt` | One phrase per line. If a message contains any of them, the bot shows the crisis response. |
| `crisis_message.md` | The fixed, human-reviewed text shown on a crisis. The model never rewrites it. |
| `disclaimer.md` | Shown on every screen of the app. |
| `never_do.md` | Rules the answer generation must follow. |

## How crisis detection works

1. **Keyword check** — fast and offline, against `crisis_keywords.txt`.
2. **Claude screener** — catches indirect language the keywords miss (e.g. "I finally figured out my exit plan"). Runs only when `ANTHROPIC_API_KEY` is set; when unsure, it answers CRISIS.

The message is escalated if **either** layer fires.

## Principles

1. **The safety check runs first** on every message.
2. **Over-flag, never under-flag.** A false alarm is OK; a missed crisis is not.
3. **Include indirect phrases** ("I don't want to be here anymore", "everyone would be better off without me"), not just obvious words.
4. Every change to `crisis_message.md` or `crisis_keywords.txt` is reviewed by Sarah before merging.

To test changes, run `python agents/safety.py` and the crisis prompts in `eval/`.
