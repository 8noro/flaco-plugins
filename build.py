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
    out.append({"id": f.stem, "name": m["name"], "version": m["version"], "description": m.get("description", ""),
                "min_app": m.get("min_app", "3.36"), "file": f"plugins/{f.name}",
                "sha256": hashlib.sha256(f.read_bytes()).hexdigest()})
(root / "index.json").write_text(json.dumps({"plugins": out}, ensure_ascii=False, indent=1) + "\n", "utf-8")
print(len(out), "plugins")
