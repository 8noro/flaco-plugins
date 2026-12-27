"""Busca en Discogs y trae sus fotos, para usarlas como arte del vinilo."""
import json
import re
import urllib.error
import urllib.parse
import urllib.request

AGENT = "FLACoLocalDiscogs/1.0"
API = "https://api.discogs.com"


def setup(flaco):
    from flask import Response, request

    def get(url):
        token = flaco.settings()["token"].strip()
        headers = {"User-Agent": AGENT}
        if token and url.startswith(API):
            headers["Authorization"] = f"Discogs token={token}"
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=15) as r:
            return r.read(8_000_000), r.headers.get_content_type()

    def ask(path, **query):
        if not flaco.settings()["token"].strip():
            return {"error": "Poné tu token en Plugins → Arte desde Discogs → Configurar"}, 400
        try:
            return json.loads(get(API + path + ("?" + urllib.parse.urlencode(query) if query else ""))[0])
        except urllib.error.HTTPError as e:
            return {"error": {401: "El token no es válido", 429: "Discogs pide esperar un minuto"}.get(e.code, f"Discogs respondió {e.code}")}, 502
        except (OSError, ValueError):
            return {"error": "No pude conectar con Discogs"}, 502

    @flaco.route("/search")
    def search():
        q = request.args.get("q", "").strip()
        link = re.search(r"discogs\.com/.*?(release|master)/(\d+)", q)
        if link:
            return {"results": [{"type": link[1], "id": int(link[2]), "title": f"Enlace pegado: {link[1]} {link[2]}"}]}
        data = ask("/database/search", q=q, type="release", per_page=30)
        return data

    @flaco.route("/photos/<any(release,master):kind>/<int:ident>")
    def photos(kind, ident):
        return ask(f"/{kind}s/{ident}")

    @flaco.route("/img")
    def image():
        url = request.args.get("url", "")
        if urllib.parse.urlsplit(url).scheme != "https" or urllib.parse.urlsplit(url).hostname != "i.discogs.com":
            return {"error": "dirección no permitida"}, 400
        try:
            body, kind = get(url)
        except OSError:
            return {"error": "No pude bajar la imagen"}, 502
        return Response(body, mimetype=kind)
