# Krishna AI

A personal AI assistant for the desktop (Windows, macOS, Linux): live voice conversation, animated HUD,
long-term memory, task and reminder tools, screen and camera understanding, web search, plugins and
approval-based computer control.

> Krishna AI is adapted from **Mark 58 — JARVIS** by FatihMakes, used under
> [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (non-commercial use only).
> See [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE).

## Setup
Requires Python 3.11, 3.12 or 3.13, a microphone and speakers.

```bash
python -m venv venv
venv\Scripts\activate      # Windows (macOS/Linux: source venv/bin/activate)
python setup.py
python main.py
```

On first launch, enter a free Gemini API key from https://aistudio.google.com/apikey.
It is saved in `config/api_keys.json`. Never share or commit that file.

## Settings
Open the ⚙ panel in the app for engines and providers, wake word (the built-in phrase is "Hey Jarvis")
and plugins.

## Adding your own features
Plugins live in `plugins/`. Start from `plugins/_template.py` and see `AGENTS.md` for the plugin rules.
