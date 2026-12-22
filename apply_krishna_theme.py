"""Gives the Krishna HUD a new look: midnight indigo panels, peacock-teal lines, gold highlights.

Run it from the Krishna-AI folder (the one with main.py):
    python apply_krishna_theme.py          # apply
    python apply_krishna_theme.py --undo   # go back to the cyan look
Originals are saved in theme_backup/ first. Colours only; no logic is touched.
"""
import json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BACKUP = ROOT / "theme_backup"
MAP = {  # old cyan HUD colour -> new Krishna colour
    "#00060a": "#04030f", "#010d14": "#0a0820", "#010f18": "#0c0a26",
    "#0d3347": "#241f5c", "#1a5c7a": "#3a3490", "#0f4060": "#2e2878",
    "#00d4ff": "#22d3c5", "#007a99": "#14877f", "#001f2e": "#07242a",
    "#8ffcff": "#a8f5ea", "#3a8a9a": "#7d92b8", "#5ab8cc": "#8fd3d6",
    "#d8f8ff": "#eafcff", "#000d14": "#03020c", "#011520": "#0a0a24",
    "#000d12": "#03020c", "#ff6b00": "#ff9f1c", "#ffcc00": "#ffd166",
    "#ffb547": "#ffc247",
}
SKIP = {"theme_backup", "venv", ".git", "__pycache__"}


def files():
    for p in ROOT.rglob("*.py"):
        if p.name != Path(__file__).name and not SKIP & set(p.relative_to(ROOT).parts):
            yield p


def undo():
    if not BACKUP.exists():
        sys.exit("No theme_backup folder found, nothing to undo.")
    for b in BACKUP.rglob("*"):
        if b.is_file():
            shutil.copy2(b, ROOT / b.relative_to(BACKUP))
    print("Restored the original look.")


def apply():
    if BACKUP.exists():
        sys.exit("theme_backup already exists: the theme is applied. Use --undo first.")
    rx = re.compile("|".join(re.escape(k) for k in MAP), re.I)
    changed = 0
    targets = list(files()) + [ROOT / "config" / "api_keys.json"]
    for p in targets:
        if not p.exists():
            continue
        raw = p.read_bytes()
        text = raw.decode("utf-8", errors="surrogateescape")
        if p.suffix == ".json":  # a saved old default accent would recolour everything back
            try:
                data = json.loads(text)
                if str(data.get("ui_color", "")).lower() == "#00d4ff":
                    del data["ui_color"]
                    new = json.dumps(data, indent=2, ensure_ascii=False)
                else:
                    continue
            except Exception:
                continue
        else:
            new = rx.sub(lambda m: MAP[m.group().lower()], text)
        if new != text:
            dest = BACKUP / p.relative_to(ROOT)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(raw)
            p.write_bytes(new.encode("utf-8", errors="surrogateescape"))
            changed += 1
    print(f"Done: {changed} files updated. Start the app with: python main.py")


if __name__ == "__main__":
    undo() if "--undo" in sys.argv else apply()