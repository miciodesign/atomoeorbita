"""Cerca su Wikidata e Wikimedia Commons una foto per ogni punto della mappa.

Gira su GitHub Actions (il workflow foto.yml), perché serve accesso a Wikimedia.
Scrive _src/data/foto.json: {nome del sito: {thumb, file, autore, licenza, licenza_url}}.
Le foto vengono solo collegate (hotlink da upload.wikimedia.org), con autore e licenza.
"""
import json, math, re, html, time, pathlib, urllib.parse, urllib.request

SRC = pathlib.Path(__file__).parent
UA = "AtomoEOrbitaBot/1.0 (https://atomoeorbita.it; redazione@atomoeorbita.it)"

# Voci di Wikipedia per i siti spaziali (lingua:titolo). Dove la voce avrebbe solo un logo, niente.
SPAZIO_WIKI = {
    "Centre Spatial Guyanais (Kourou)": "en:Guiana Space Centre",
    "Cape Canaveral e Kennedy Space Center": "en:Kennedy Space Center Launch Complex 39",
    "Vandenberg": "en:Vandenberg Space Force Base",
    "Wallops (MARS)": "en:Mid-Atlantic Regional Spaceport",
    "Starbase (Boca Chica)": "en:Starbase",
    "Pacific Spaceport Complex": "en:Pacific Spaceport Complex – Alaska",
    "Rocket Lab Launch Complex 1": "en:Rocket Lab Launch Complex 1",
    "Baikonur": "en:Baikonur Cosmodrome",
    "Vostochny": "en:Vostochny Cosmodrome",
    "Plesetsk": "en:Plesetsk Cosmodrome",
    "Jiuquan": "en:Jiuquan Satellite Launch Center",
    "Taiyuan": "en:Taiyuan Satellite Launch Center",
    "Xichang": "en:Xichang Satellite Launch Center",
    "Wenchang": "en:Wenchang Space Launch Site",
    "Tanegashima": "en:Tanegashima Space Center",
    "Uchinoura": "en:Uchinoura Space Center",
    "Satish Dhawan (Sriharikota)": "en:Satish Dhawan Space Centre",
    "Naro": "en:Naro Space Center",
    "Imam Khomeini (Semnan)": "en:Imam Khomeini Spaceport",
    "Sohae": "en:Sohae Satellite Launching Station",
    "Palmachim": "en:Palmachim Airbase",
    "Alcântara": "en:Alcântara Space Center",
    "Andøya Spaceport": "en:Andøya Space",
    "SaxaVord": "en:SaxaVord Spaceport",
    "Esrange": "en:Esrange",
    "Centro spaziale Luigi Broglio (Malindi)": "en:Broglio Space Center",
    "Spazioporto di Grottaglie": "en:Taranto-Grottaglie Airport",
    "Centro spaziale del Fucino": "en:Fucino Space Centre",
    "ESA ESRIN, Frascati": "en:ESRIN",
}

# Abbinamenti verificati a mano come sbagliati (la foto mostra un impianto vicino o un modellino).
ESCLUSI = {"Lingao", "Fangjiashan", "Tarapur"}

SCARTA = re.compile(r"(logo|locator|location|map|mappa|karte|flag|emblem|seal|insignia|patch|diagram|kaavio|scheme|schema|model|flare|panoramio|alveo|\.svg$|\.pdf$|\.tiff?$)", re.I)

# Ricerca di riserva su Commons, se la voce di Wikipedia non ha una foto adatta.
SPAZIO_CERCA = {
    "Centre Spatial Guyanais (Kourou)": "Guiana Space Centre Ariane launch",
    "Starbase (Boca Chica)": "Starbase Boca Chica Starship launch site",
    "Plesetsk": "Plesetsk Cosmodrome",
    "Taiyuan": "Taiyuan Satellite Launch Center",
    "Naro": "Naro Space Center",
    "Alcântara": "Alcântara Launch Center",
    "Andøya Spaceport": "Andøya Space Center",
    "Centro spaziale del Fucino": "Telespazio Fucino antenne",
}


def get(url, params=None):
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    for i in range(4):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:  # noqa: BLE001
            print("retry", i, e)
            time.sleep(5 * (i + 1))
    raise RuntimeError(url)


def km(a, b, c, d):
    p = math.pi / 180
    h = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def norm(t):
    return re.sub(r"[^a-z0-9]", "", t.lower())


def centrali_wikidata():
    q = """SELECT ?item ?itemLabel ?coord ?image WHERE {
      ?item wdt:P31/wdt:P279* wd:Q134447; wdt:P625 ?coord; wdt:P18 ?image.
      SERVICE wikibase:label { bd:serviceParam wikibase:language "en,fr,de,es,ru,zh,ja". }
    }"""
    data = get("https://query.wikidata.org/sparql", {"query": q, "format": "json"})
    out = []
    for b in data["results"]["bindings"]:
        m = re.match(r"Point\(([-\d.eE]+) ([-\d.eE]+)\)", b["coord"]["value"])
        if not m:
            continue
        f = urllib.parse.unquote(b["image"]["value"].rsplit("/", 1)[-1])
        out.append({"label": b.get("itemLabel", {}).get("value", ""), "lon": float(m[1]), "lat": float(m[2]), "file": f})
    print("Wikidata: centrali con foto", len(out))
    return out


def scegli_centrale(s, cand):
    best, bd = None, 1e9
    tok = norm(s["n"].split("(")[0])[:6]
    for c in cand:
        if SCARTA.search(c["file"]):
            continue
        d = km(s["lat"], s["lon"], c["lat"], c["lon"])
        if tok and tok in norm(c["label"]):
            d -= 6  # il nome coincide: preferiscilo
        if d < bd:
            best, bd = c, d
    return best if best and bd < 6 else None


def pageimage(spec):
    lang, title = spec.split(":", 1)
    d = get(f"https://{lang}.wikipedia.org/w/api.php", {
        "action": "query", "titles": title, "prop": "pageimages", "piprop": "name",
        "redirects": 1, "format": "json", "formatversion": 2})
    pages = d.get("query", {}).get("pages", [])
    if pages and pages[0].get("pageimage"):
        return pages[0]["pageimage"]
    return None


def cerca_commons(q, minw=0):
    """Primo risultato utile della ricerca su Commons. Con minw scarta le immagini più strette (sgranate)."""
    d = get("https://commons.wikimedia.org/w/api.php", {
        "action": "query", "generator": "search", "gsrsearch": q + " filetype:bitmap", "gsrnamespace": 6,
        "gsrlimit": 15, "prop": "imageinfo", "iiprop": "size", "format": "json", "formatversion": 2})
    pagine = sorted(d.get("query", {}).get("pages", []), key=lambda p: p.get("index", 99))
    for p in pagine:
        f = p["title"][5:]
        w = ((p.get("imageinfo") or [{}])[0]).get("width", 0)
        if not SCARTA.search(f) and re.search(r"\.(jpe?g|png|webp)$", f, re.I) and w >= minw:
            return f
    return None


def risolvi(specs, minw=0):
    """Prova in ordine: "File:Nome.jpg", "en:Titolo voce" (foto principale), "cerca:parole" (ricerca su Commons)."""
    for spec in specs:
        if spec.startswith("File:"):
            f = spec[5:]
        elif spec.startswith("cerca:"):
            f = cerca_commons(spec[6:], minw)
        else:
            f = pageimage(spec)
        time.sleep(0.5)
        if f and not SCARTA.search(f):
            return f, spec
    return None


def pulisci(t):
    t = re.sub(r"<[^>]+>", "", html.unescape(t or "")).strip()
    return re.sub(r"\s+", " ", t)[:80]


def info_commons(files):
    res = {}
    files = list(dict.fromkeys(files))
    for i in range(0, len(files), 40):
        chunk = files[i:i + 40]
        d = get("https://commons.wikimedia.org/w/api.php", {
            "action": "query", "titles": "|".join("File:" + f for f in chunk),
            "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": 1280,
            "format": "json", "formatversion": 2})
        norm_map = {n["to"]: n["from"] for n in d.get("query", {}).get("normalized", [])}
        for p in d.get("query", {}).get("pages", []):
            ii = (p.get("imageinfo") or [None])[0]
            if not ii:
                continue
            md = ii.get("extmetadata", {})
            lic = pulisci(md.get("LicenseShortName", {}).get("value"))
            if not lic:
                continue
            key = p["title"][5:]
            res[key] = {
                "thumb": ii.get("thumburl") or ii["url"],
                "file": ii.get("descriptionurl"),
                "autore": pulisci(md.get("Artist", {}).get("value")) or "autore su Commons",
                "licenza": lic,
                "licenza_url": md.get("LicenseUrl", {}).get("value", ""),
            }
        time.sleep(1)
    return res


DEST = SRC / "static" / "foto"


def slugify(t):
    import unicodedata
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:60]


def scarica(url, dest_base, sizes):
    """Scarica la miniatura da Commons e la salva in JPEG alle larghezze indicate."""
    from io import BytesIO
    from PIL import Image
    if all((DEST / f"{dest_base}-{w}.jpg").exists() for w in sizes):
        return True
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for i in range(5):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                data = r.read()
            break
        except Exception as e:  # noqa: BLE001
            print("download retry", i, url[-60:], e)
            time.sleep(10 * (i + 1))
    else:
        return False
    im = Image.open(BytesIO(data))
    im.seek(0)
    im = im.convert("RGB")
    DEST.mkdir(parents=True, exist_ok=True)
    for w in sizes:
        x = im.copy()
        if x.width > w:
            x = x.resize((w, round(x.height * w / x.width)), Image.LANCZOS)
        x.save(DEST / f"{dest_base}-{w}.jpg", "JPEG", quality=80, optimize=True, progressive=True)
    time.sleep(0.5)
    return True


def main():
    centrali = json.loads((SRC / "data/centrali.json").read_text(encoding="utf-8"))["sites"]
    spazio = json.loads((SRC / "data/spazio.json").read_text(encoding="utf-8"))["sites"]
    scelte = {}
    cand = centrali_wikidata()
    for s in centrali:
        c = None if s["n"] in ESCLUSI else scegli_centrale(s, cand)
        if c:
            scelte[s["n"]] = (c["file"], c["label"])
    for s in spazio:
        specs = [x for x in (SPAZIO_WIKI.get(s["n"]),) if x] + (["cerca:" + SPAZIO_CERCA[s["n"]]] if s["n"] in SPAZIO_CERCA else [])
        r = risolvi(specs)
        if r:
            scelte[s["n"]] = r
    # articoli: riga "foto: en:Titolo voce" oppure "foto: File:Nome.jpg" nel front matter
    for art in sorted((SRC / "content/articoli").glob("*.md")):
        t = art.read_text(encoding="utf-8")
        m, sl = re.search(r"^foto:\s*(.+)$", t, re.M), re.search(r"^slug:\s*(.+)$", t, re.M)
        if not (m and sl):
            continue
        # per gli articoli la foto apre la pagina a 1200 px: dalla ricerca solo immagini larghe almeno 800 px
        r = risolvi([x.strip() for x in m[1].strip().strip('"').split("|")], minw=800)
        if r:
            scelte["articolo:" + sl[1].strip()] = r
    info = info_commons([f for f, _ in scelte.values()])
    out = {}
    for n, (f, origine) in scelte.items():
        k = f.replace("_", " ")
        k = k[0].upper() + k[1:]
        if k in info:
            art = n.startswith("articolo:")
            base = ("a-" if art else "m-") + slugify(n.split(":", 1)[-1] if art else n)
            sizes = (1280, 640) if art else (480,)
            # ogni foto prende il nome dal file di Commons: se cambia la foto, cambia il nome
            base += "-" + slugify(k)[:20]
            if scarica(info[k]["thumb"], base, sizes):
                out[n] = dict(info[k], origine=origine, locale={w: f"/assets/foto/{base}-{w}.jpg" for w in sizes})
    tenuti = {pathlib.Path(u).name for v in out.values() for u in v["locale"].values()}
    for f in DEST.glob("*.jpg"):
        if f.name not in tenuti:
            f.unlink()
    print("Foto trovate:", len(out), "su", len(centrali) + len(spazio))
    (SRC / "data/foto.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")


if __name__ == "__main__":
    main()
