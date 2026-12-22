# Krishna AI

![Krishna HUD](docs/krishna_hud.png)

A voice-first desktop AI assistant with live conversation, an animated HUD, long-term memory, reminders, screen understanding and approval-based computer control.

> Adapted from **Mark 58 — JARVIS** by FatihMakes, used under
> [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (non-commercial use only).
> See [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE).

## Features
- Live voice conversation (Gemini Live)
- Animated HUD with system gauges, a communications log and a command box
- Long-term memory, tasks and reminders
- Screen and camera understanding
- Web search
- Plugin system for adding new tools
- Approval-based computer control

## What I added
- Midnight indigo, peacock teal and gold HUD theme
- Document Q&A plugin: keyword-ranked retrieval over PDF, text and Markdown files, with page citations

## Tech stack
Python · PyQt6 · Gemini Live API · pypdf

## Setup
Requires Python 3.11 to 3.13, a microphone and a free [Gemini API key](https://aistudio.google.com/apikey).

```bash
python -m venv venv
venv\Scripts\activate      # macOS/Linux: source venv/bin/activate
python setup.py
python main.py
```

On first launch, enter your API key. It is stored locally in `config/api_keys.json` and is never committed.

## Adding your own features
Plugins live in `plugins/`. Copy `plugins/_template.py`, rename it and fill in `PLUGIN` and `run()`. See `AGENTS.md` for the rules.

## Credits
Base project: Mark 58 — JARVIS by FatihMakes (CC BY-NC 4.0). Customised and extended as Krishna AI.
