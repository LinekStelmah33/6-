
from pathlib import Path
import json

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
IMAGES = DATA / "images"

def read_json(name: str):
    p = DATA / name
    if not p.exists():
        return {}
    return json.loads(p.read_text(encoding="utf-8"))

def read_text(name: str) -> str:
    p = DATA / name
    return p.read_text(encoding="utf-8") if p.exists() else ""

def image_path(name: str):
    p = IMAGES / name
    return p if p.exists() else None
