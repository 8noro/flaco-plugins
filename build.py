#!/usr/bin/env python3
"""Regenera index.json a partir de plugins/*.flacpl. Correlo antes de cada commit."""
import hashlib
import json
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent


def text_or_list(value):
    """Keep metadata arrays intact and never turn scalar text into a list."""
    if isinstance(value, list):
        return [str(item).strip() for item in value if isinstance(item, (str, int, float)) and str(item).strip()]
    if value is None:
        return ""
    return str(value)


def string_list(value):
    """Return a clean list of strings for fields such as os."""
    if isinstance(value, (list, tuple)):
        return list(dict.fromkeys(
            str(item).strip()
            for item in value
            if isinstance(item, (str, int, float)) and str(item).strip()
        ))
    if isinstance(value, str) and value.strip():
        return [value.strip()]
    return []


out = []
for f in sorted((root / "plugins").glob("*.flacpl")):
    with zipfile.ZipFile(f) as z:
        if "plugin.json" not in z.namelist():
            found = [n for n in z.namelist() if n.endswith("plugin.json")]
            raise SystemExit(f"{f.name}: no tiene plugin.json en la raíz del zip. " +
                             (f"Está en {found[0]}: comprimí el contenido de la carpeta, no la carpeta."
                              if found else "No está en ningún lado del archivo."))
        m = json.loads(z.read("plugin.json").decode("utf-8-sig"))
    media = root / "media" / f.stem
    about = media / "about.md"
    extra = {k: text_or_list(m.get(k, "")) for k in ("author", "author_url", "created", "updated")}
    extra["about"] = about.read_text("utf-8") if about.exists() else ""
    extra["images"] = sorted(p.name for p in media.glob("*") if p.stem != "icon" and p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".gif"))
    extra["os"] = string_list(m.get("os", []))
    extra["icon"] = "icon.svg" if (media / "icon.svg").exists() else ""
    if m.get("type") == "theme":             # temas: la tienda dibuja la vista previa con estos colores
        extra.update(type="theme", base=m.get("base", "dark"), colors=m.get("colors", {}))
    if m.get("native"):                      # parte nativa (Rust): qué binarios trae
        with zipfile.ZipFile(f) as z:
            built = sorted({n.split("/")[1] for n in z.namelist()
                            if n.startswith("bin/") and n.count("/") == 2 and Path(n).stem == m["native"]})
        if not built:
            raise SystemExit(f'{f.name}: dice "native" pero no trae ningún binario en bin/<sistema>-<procesador>/')
        extra.update(native=str(m["native"]), platforms=built)
    out.append({**extra, "id": f.stem, "name": m["name"], "version": m["version"], "description": m.get("description", ""),
                "min_app": m.get("min_app", "3.36"), "file": f"plugins/{f.name}",
                "sha256": hashlib.sha256(f.read_bytes()).hexdigest()})
(root / "index.json").write_text(json.dumps({"plugins": out}, ensure_ascii=False, indent=1) + "\n", "utf-8")
print(len(out), "plugins")