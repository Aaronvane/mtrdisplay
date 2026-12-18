"""Generate photos.json from the photos/ folder. Run: python make_photos.py"""
import json
import os
from urllib.parse import quote

EXTS = (".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp")
folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "photos")

names = sorted(f for f in os.listdir(folder) if f.lower().endswith(EXTS))
with open(os.path.join(os.path.dirname(folder), "photos.json"), "w", encoding="utf-8") as fh:
    json.dump([quote(n) for n in names], fh, indent=1)

print(f"Wrote photos.json with {len(names)} photos")
