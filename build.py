#!/usr/bin/env python3
"""Regenera index.json a partir de plugins/*.flacpl. Correlo antes de cada commit."""
import hashlib
import json
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent
out = []
for f in sorted((root / "plugins").glob("*.flacpl")):
    with zipfile.ZipFile(f) as z:
        m = json.loads(z.read("plugin.json").decode("utf-8-sig"))
    media = root / "media" / f.stem
    about = media / "about.md"
    extra = {k: m.get(k, "") for k in ("author", "author_url", "created", "updated")}
    extra["about"] = about.read_text("utf-8") if about.exists() else ""
    extra["images"] = sorted(p.name for p in media.glob("*") if p.stem != "icon" and p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".gif"))
    extra["os"] = m.get("os", [])
    extra["icon"] = "icon.svg" if (media / "icon.svg").exists() else ""
    out.append({**extra, "id": f.stem, "name": m["name"], "version": m["version"], "description": m.get("description", ""),
                "min_app": m.get("min_app", "3.36"), "file": f"plugins/{f.name}",
                "sha256": hashlib.sha256(f.read_bytes()).hexdigest()})
(root / "index.json").write_text(json.dumps({"plugins": out}, ensure_ascii=False, indent=1) + "\n", "utf-8")
print(len(out), "plugins")
