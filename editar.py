#!/usr/bin/env python3
"""Edita la versión, el icono o la metadata de un plugin.

Actualiza a la vez el .flacpl (plugin.json, icono, about), la carpeta media/
y vuelve a generar index.json con build.py.
"""
import argparse
import copy
import datetime
import json
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLUGINS = ROOT / "plugins"
MEDIA = ROOT / "media"
VERSION_RE = re.compile(r"^\d+(\.\d+)*$")
OS_VALIDOS = ("linux", "windows", "macos")
CAMPOS_PROTEGIDOS = ("name", "version")


def fallar(msg):
    print(f"Error: {msg}", file=sys.stderr)
    raise SystemExit(1)


def buscar_plugin(nombre):
    """Acepta el id, el nombre del archivo o un prefijo si no es ambiguo."""
    base = Path(nombre).name
    if base.endswith(".flacpl"):
        base = base[:-len(".flacpl")]
    ruta = PLUGINS / f"{base}.flacpl"
    if ruta.exists():
        return ruta
    candidatos = sorted(p for p in PLUGINS.glob("*.flacpl")
                        if p.stem.lower().startswith(base.lower()) or base.lower() in p.stem.lower())
    if len(candidatos) == 1:
        return candidatos[0]
    if candidatos:
        fallar(f"«{nombre}» es ambiguo. Podés ser: " + ", ".join(p.stem for p in candidatos))
    fallar(f"No existe el plugin «{nombre}». Mirá la lista con: python3 editar.py listar")


def leer_plugin(ruta):
    with zipfile.ZipFile(ruta) as z:
        if "plugin.json" not in z.namelist():
            fallar(f"{ruta.name}: no tiene plugin.json en la raíz del zip.")
        meta = json.loads(z.read("plugin.json").decode("utf-8-sig"))
    return meta


def formatear(valor):
    texto = json.dumps(valor, ensure_ascii=False) if isinstance(valor, (list, dict, bool)) else str(valor)
    return texto if len(texto) <= 90 else texto[:87] + "..."


def escribir_atomico(ruta, datos):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=ruta.parent, prefix=ruta.name + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(datos)
        os.replace(tmp, ruta)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def escribir_flacpl(ruta, reemplazos):
    """Crea un .flacpl nuevo con los archivos reemplazados y conserva el resto."""
    fd, tmp = tempfile.mkstemp(dir=ruta.parent, prefix=ruta.name + ".", suffix=".tmp")
    os.close(fd)
    ahora = datetime.datetime.now().timetuple()[:6]
    try:
        with zipfile.ZipFile(ruta) as zin, zipfile.ZipFile(tmp, "w") as zout:
            escritos = set()
            for info in zin.infolist():
                if info.filename in reemplazos:
                    datos = reemplazos[info.filename]
                    fecha = ahora
                    escritos.add(info.filename)
                else:
                    datos = zin.read(info)
                    fecha = info.date_time
                zi = zipfile.ZipInfo(info.filename, fecha)
                zi.compress_type = info.compress_type
                zi.external_attr = info.external_attr
                zi.internal_attr = info.internal_attr
                zi.create_system = info.create_system
                zi.comment = info.comment
                zi.extra = info.extra
                zout.writestr(zi, datos)
            for nombre, datos in reemplazos.items():
                if nombre in escritos:
                    continue
                zi = zipfile.ZipInfo(nombre, ahora)
                zi.compress_type = zipfile.ZIP_DEFLATED
                zi.external_attr = (0o100644 & 0o777) << 16
                zout.writestr(zi, datos)
        with zipfile.ZipFile(tmp) as z:
            malo = z.testzip()
            if malo:
                raise RuntimeError(f"el zip quedó dañado en {malo}")
        os.replace(tmp, ruta)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def subir_version(version):
    if not VERSION_RE.match(str(version)):
        fallar(f"La versión actual «{version}» no tiene formato tipo 1.2 o 1.2.3.")
    partes = str(version).split(".")
    partes[-1] = str(int(partes[-1]) + 1)
    return ".".join(partes)


def validar(meta):
    if not str(meta.get("name", "")).strip():
        fallar("El plugin tiene que tener un nombre (name) no vacío.")
    version = str(meta.get("version", "")).strip()
    if not VERSION_RE.match(version):
        fallar(f"Versión inválida «{version}». Usá algo tipo 1.2 o 1.2.3.")
    meta["version"] = version
    if "os" in meta:
        if not isinstance(meta["os"], list) or not meta["os"]:
            fallar("os tiene que ser una lista con al menos un sistema.")
        meta["os"] = list(dict.fromkeys(str(s).strip().lower() for s in meta["os"] if str(s).strip()))
        malos = [s for s in meta["os"] if s not in OS_VALIDOS]
        if malos:
            fallar(f"Sistema no válido: {', '.join(malos)}. Usá: {', '.join(OS_VALIDOS)}.")
    if "api" in meta and (not isinstance(meta["api"], int) or meta["api"] < 1):
        fallar("api tiene que ser un número entero positivo.")


def cmd_listar():
    filas = []
    for ruta in sorted(PLUGINS.glob("*.flacpl")):
        meta = leer_plugin(ruta)
        filas.append((ruta.stem, str(meta.get("version", "")), str(meta.get("name", ""))))
    ancho = max((len(f[0]) for f in filas), default=10)
    for pid, ver, nombre in filas:
        print(f"{pid:<{ancho}}  {ver:<8}  {nombre}")
    print(f"\n{len(filas)} plugins")


def cmd_ver(ruta):
    meta = leer_plugin(ruta)
    sid = ruta.stem
    media = MEDIA / sid
    print(f"Plugin: {sid}")
    print(f"Archivo: plugins/{ruta.name} ({ruta.stat().st_size} bytes)")
    print(json.dumps(meta, ensure_ascii=False, indent=2))
    icono = media / "icon.svg"
    about = media / "about.md"
    imagenes = sorted(p.name for p in media.glob("*")
                      if p.stem != "icon" and p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".gif"))
    print("Media:")
    print(f"  icono: {'sí (' + icono.name + ')' if icono.exists() else 'no'}")
    print(f"  about: {'sí (' + about.name + ')' if about.exists() else 'no'}")
    print(f"  imágenes: {', '.join(imagenes) if imagenes else 'ninguna'}")


def leer_about(valor):
    ruta = Path(valor).expanduser()
    if ruta.is_file():
        texto = ruta.read_text("utf-8-sig")
    elif ruta.suffix.lower() in (".md", ".txt") or "/" in valor or "\\" in valor:
        fallar(f"No encontré el archivo de about: {ruta}")
    else:
        texto = valor
    if not texto.endswith("\n"):
        texto += "\n"
    return texto.encode("utf-8")


def leer_icono(valor):
    ruta = Path(valor).expanduser()
    if not ruta.is_file():
        fallar(f"No encontré el icono: {ruta}")
    if ruta.suffix.lower() != ".svg":
        fallar("El icono tiene que ser un archivo .svg (el .flacpl y la tienda usan icon.svg).")
    datos = ruta.read_bytes()
    if not datos.strip() or b"<svg" not in datos.lower():
        fallar(f"{ruta} no parece un SVG válido.")
    return datos


def cmd_editar(ruta, args):
    sid = ruta.stem
    viejo = leer_plugin(ruta)
    meta = copy.deepcopy(viejo)
    cambios = []          # (campo, antes, después)
    otros = []            # cambios fuera de plugin.json (icono, about)
    reemplazos = {}       # nombre dentro del zip -> bytes nuevos

    def cambiar(clave, valor, etiqueta=None):
        if meta.get(clave) != valor or clave not in meta:
            cambios.append((etiqueta or clave, meta.get(clave, "(no estaba)"), valor))
        meta[clave] = valor

    # Versión
    if args.nueva_version is not None and args.bump:
        fallar("Elegí una sola opción: --version o --bump.")
    if args.nueva_version is not None:
        cambiar("version", args.nueva_version.strip())
    elif args.bump:
        cambiar("version", subir_version(viejo.get("version", "")))

    # Metadata con nombre conocido
    for clave, valor in (("name", args.nombre), ("description", args.descripcion),
                         ("author", args.autor), ("author_url", args.autor_url),
                         ("min_app", args.min_app), ("api", args.api)):
        if valor is not None:
            cambiar(clave, valor)

    if args.os is not None:
        sistemas = [s.strip().lower() for s in args.os.split(",") if s.strip()]
        if not sistemas:
            fallar("--os necesita al menos un sistema (ejemplo: linux,windows).")
        cambiar("os", sistemas)

    # Campos libres: --set clave=valor (valor en JSON o texto) y --del clave
    tocados = set()
    for item in args.set or []:
        if "=" not in item:
            fallar(f"--set espera clave=valor, no «{item}».")
        clave, bruto = item.split("=", 1)
        clave = clave.strip()
        if not clave:
            fallar("--set necesita una clave antes del =.")
        try:
            valor = bruto if isinstance(meta.get(clave), str) else json.loads(bruto)
        except json.JSONDecodeError:
            valor = bruto
        cambiar(clave, valor)
        tocados.add(clave)
    for clave in args.del_ or []:
        clave = clave.strip()
        if clave in CAMPOS_PROTEGIDOS:
            fallar(f"No se puede Borrar «{clave}»: es obligatorio.")
        if clave in meta:
            cambios.append((clave, meta[clave], "(borrado)"))
            del meta[clave]
            tocados.add(clave)

    # Icono y about (se escriben después de validar)
    media = MEDIA / sid
    pendientes_media = []
    with zipfile.ZipFile(ruta) as z:
        nombres_zip = z.namelist()
        icono_zip = z.read("icon.svg") if "icon.svg" in nombres_zip else None

    if args.icon is not None:
        datos_icono = leer_icono(args.icon)
        icono_media = media / "icon.svg"
        cambio_media = not icono_media.exists() or icono_media.read_bytes() != datos_icono
        if cambio_media:
            pendientes_media.append((icono_media, datos_icono))
        if icono_zip != datos_icono:
            reemplazos["icon.svg"] = datos_icono
        if cambio_media or icono_zip != datos_icono:
            otros.append("icono actualizado (media y .flacpl)")

    if args.about is not None:
        datos_about = leer_about(args.about)
        about_media = media / "about.md"
        cambio_media = not about_media.exists() or about_media.read_bytes() != datos_about
        if cambio_media:
            pendientes_media.append((about_media, datos_about))
        cambio_zip = False
        if "about.md" in nombres_zip:
            with zipfile.ZipFile(ruta) as z:
                cambio_zip = z.read("about.md") != datos_about
            if cambio_zip:
                reemplazos["about.md"] = datos_about
        if cambio_media or cambio_zip:
            otros.append("about.md actualizado (media)" + (" y .flacpl" if "about.md" in nombres_zip else ""))

    # Fecha de actualización automática
    fecha_explicita = "updated" in tocados
    hay_cambios = meta != viejo or bool(otros)
    fecha = datetime.date.today().isoformat()
    if hay_cambios and not args.no_fecha and not fecha_explicita and viejo.get("updated") != fecha:
        cambios.append(("updated", viejo.get("updated", "(no estaba)"), fecha))
        meta["updated"] = fecha

    validar(meta)

    # Si el usuario puso solo versión y ya era la misma, no hay nada que hacer
    if meta != viejo:
        texto = json.dumps(meta, ensure_ascii=False, indent=1) + "\n"
        reemplazos["plugin.json"] = texto.encode("utf-8")

    if not reemplazos and not otros:
        print(f"{sid}: sin cambios.")
        return

    for destino, datos in pendientes_media:
        escribir_atomico(destino, datos)
    if reemplazos:
        escribir_flacpl(ruta, reemplazos)

    # Regenerar index.json con la misma lógica que build.py
    build = subprocess.run([sys.executable, str(ROOT / "build.py")], cwd=ROOT,
                           capture_output=True, text=True)
    if build.returncode != 0:
        fallar("build.py falló; index.json puede haber quedado viejo.\n" + (build.stderr or build.stdout).strip())

    print(f"{sid}: cambios guardados.")
    for clave, antes, despues in cambios:
        print(f"  {clave}: {formatear(antes)} -> {formatear(despues)}")
    for linea in otros:
        print(f"  {linea}")
    print(f"  .flacpl: plugins/{ruta.name}")
    print(f"  índice: {build.stdout.strip()}")


def construir_parser():
    p = argparse.ArgumentParser(
        prog="editar.py",
        description="Edita versión, icono y metadata de un plugin y actualiza .flacpl, media/ e index.json.",
        epilog=(
            "Ejemplos:\n"
            "  python3 editar.py listar\n"
            "  python3 editar.py ver numpad\n"
            "  python3 editar.py numpad --version 0.3\n"
            "  python3 editar.py numpad --bump\n"
            "  python3 editar.py numpad --nombre \"Numpad\" --autor Oron_8 --min-app 3.52\n"
            "  python3 editar.py numpad --os linux,windows\n"
            "  python3 editar.py numpad --icon icono.svg\n"
            "  python3 editar.py numpad --about \"texto nuevo\"   (o ruta/about.md)\n"
            "  python3 editar.py numpad --set 'links=[{\"label\":\"GitHub\",\"url\":\"https://github.com/oron8\"}]'\n"
            "  python3 editar.py numpad --del links\n"
            "  python3 editar.py numpad --version 0.3 --no-fecha\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("plugin", help="id del plugin (nombre del .flacpl sin extensión)")
    p.add_argument("-V", "--version", dest="nueva_version", metavar="X.Y",
                   help="cambia la versión (ejemplo: 1.2 o 1.2.3)")
    p.add_argument("--bump", action="store_true",
                   help="sube el último número de la versión (1.6 -> 1.7)")
    p.add_argument("--nombre", metavar="TEXTO", help="cambia name")
    p.add_argument("--descripcion", metavar="TEXTO", help="cambia description")
    p.add_argument("--autor", metavar="TEXTO", help="cambia author")
    p.add_argument("--autor-url", metavar="URL", help="cambia author_url")
    p.add_argument("--min-app", metavar="X.Y", help="cambia min_app")
    p.add_argument("--api", metavar="N", type=int, help="cambia api")
    p.add_argument("--os", metavar="LISTA",
                   help="sistemas separados por coma: linux,windows,macos")
    p.add_argument("--icon", metavar="ARCHIVO.svg",
                   help="cambia el icono (media/<id>/icon.svg y el icon.svg del .flacpl)")
    p.add_argument("--about", metavar="TEXTO|ARCHIVO.md",
                   help="cambia about.md; si es una ruta a un archivo, lee ese archivo")
    p.add_argument("--set", action="append", metavar="CLAVE=VALOR",
                   help="cambia o agrega cualquier campo (el valor puede ser JSON); repetible")
    p.add_argument("--del", dest="del_", action="append", metavar="CLAVE",
                   help="borra un campo; repetible")
    p.add_argument("--no-fecha", action="store_true",
                   help="no cambia el campo updated a la fecha de hoy")
    return p


def main():
    argv = sys.argv[1:]
    if not argv or argv[0] in ("-h", "--help", "ayuda", "help"):
        construir_parser().print_help()
        return
    if argv[0] in ("listar", "lista", "list", "ls"):
        cmd_listar()
        return
    if argv[0] in ("ver", "mostrar", "show"):
        if len(argv) < 2:
            fallar("Uso: python3 editar.py ver <plugin>")
        cmd_ver(buscar_plugin(argv[1]))
        return
    parser = construir_parser()
    args = parser.parse_args(argv)
    ruta = buscar_plugin(args.plugin)
    cmd_editar(ruta, args)


if __name__ == "__main__":
    main()
