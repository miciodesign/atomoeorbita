#!/usr/bin/env python3
"""Generatore del sito atomoeorbita.it.

Legge i file Markdown in _src/content, applica i template in _src/templates
e scrive l'HTML statico nella radice del repository (che Hostinger pubblica).

Uso:  python3 _src/build.py

Contenuti:
  _src/content/articoli/AAAA-MM-GG-slug.md   articoli (front matter: title, slug,
                                              category, date, description, format,
                                              [updated], [draft], [pillar], [image])
  _src/content/numeri/*.md                   schede dati (title, slug, source, updated)
  _src/content/pagine/*.md                   pagine fisse (title, slug, [description])
"""
from __future__ import annotations

import datetime as dt
import html
import json
import re
import shutil
import sys
from pathlib import Path

import markdown
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "_src"
CONTENT = SRC / "content"
TEMPLATES = SRC / "templates"
STATIC = SRC / "static"

CONFIG = json.loads((SRC / "config.json").read_text(encoding="utf-8"))
sys.path.insert(0, str(SRC))
try:
    from rassegna import FEEDS as FEEDS_FOR_PAGE  # solo per elencare le fonti
except Exception:  # feedparser assente in locale: la pagina elenca comunque le fonti
    FEEDS_FOR_PAGE = []
SITE_URL = CONFIG["site_url"].rstrip("/")
FORMATS = CONFIG.get("formats", {})

MD = markdown.Markdown(
    extensions=["tables", "toc", "attr_list", "sane_lists", "md_in_html", "footnotes"],
    extension_configs={"toc": {"toc_depth": "2-3", "permalink": False}},
    output_format="html5",
)

env = Environment(
    loader=FileSystemLoader(str(TEMPLATES)),
    autoescape=select_autoescape(["html"]),
    trim_blocks=True,
    lstrip_blocks=True,
)


def _seo_title(t, limite=65):
    """Titolo per i motori di ricerca: toglie le parti dopo ' · ' finché sta nel limite."""
    t = (t or "").strip()
    while len(t) > limite and " · " in t:
        t = t.rsplit(" · ", 1)[0]
    return t


def _seo_desc(d, limite=155):
    """Descrizione per i motori di ricerca: taglia a fine frase o a fine parola."""
    d = " ".join((d or "").split())
    if len(d) <= limite:
        return d
    taglio = d[:limite]
    punto = max(taglio.rfind(". "), taglio.rfind("? "), taglio.rfind("! "))
    if punto >= 90:
        return taglio[:punto + 1]
    return taglio.rsplit(" ", 1)[0].rstrip(",;:") + "…"


env.filters["seo_title"] = _seo_title
env.filters["seo_desc"] = _seo_desc


# ---------------------------------------------------------------- utilities
def parse_front_matter(text: str) -> tuple[dict, str]:
    """Front matter minimale: righe `chiave: valore` fra due `---`."""
    if not text.startswith("---"):
        return {}, text
    _, fm, body = text.split("---", 2)
    meta: dict = {}
    for line in fm.strip().splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            value = [v.strip().strip("'\"") for v in value[1:-1].split(",") if v.strip()]
        elif len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        meta[key.strip()] = value
    return meta, body.lstrip("\n")


def render_markdown(body: str) -> tuple[str, str]:
    MD.reset()
    html_out = MD.convert(body)
    toc = MD.toc if getattr(MD, "toc_tokens", None) else ""
    return html_out, toc


def mark_external_links(html_out: str) -> str:
    """I link esterni si aprono in una nuova scheda. Le fonti restano `follow`:
    una testata di analisi linka le fonti primarie e vuole che Google lo veda."""
    return re.sub(
        r'<a href="(https?://(?!atomoeorbita\.it)[^"]+)"',
        r'<a href="\1" rel="noopener" target="_blank"',
        html_out,
    )


def reading_time(body: str) -> int:
    words = len(re.findall(r"\w+", body))
    return max(1, round(words / 200))


def iso(d: str) -> str:
    return dt.date.fromisoformat(d).isoformat()


def human_date(d: str) -> str:
    months = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio",
              "agosto", "settembre", "ottobre", "novembre", "dicembre"]
    date = dt.date.fromisoformat(d)
    return f"{date.day} {months[date.month - 1]} {date.year}"


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def clean_output() -> None:
    """Rimuove l'HTML generato in precedenza, lasciando sorgenti e git."""
    keep = {"_src", ".git", ".github", ".gitignore", "README.md", ".htaccess", "CNAME"}
    for item in ROOT.iterdir():
        if item.name in keep or item.name.startswith("google") and item.suffix == ".html":
            continue  # file di verifica Google Search Console
        if item.is_dir():
            shutil.rmtree(item)
        else:
            item.unlink()


# ---------------------------------------------------------------- content
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio",
        "agosto", "settembre", "ottobre", "novembre", "dicembre"]
GIORNI = ["lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica"]
EUROPA_OP = {"Arianespace", "Avio S.p.A", "Isar Aerospace", "European Space Agency", "Rocket Factory Augsburg", "Orbex", "Skyrora", "PLD Space"}
EUROPA_BASE = ("Guiana", "Andøya", "Esrange", "SaxaVord", "Sutherland")
ORBITE = {"LEO": "orbita bassa", "SSO": "orbita eliosincrona", "PO": "orbita polare", "GTO": "verso l'orbita geostazionaria",
          "GEO": "orbita geostazionaria", "MEO": "orbita media", "Sub": "volo suborbitale", "ISS": "verso la ISS",
          "Lunar": "verso la Luna", "TLI": "verso la Luna", "Heliocentric N/A": "orbita attorno al Sole", "Mars": "verso Marte"}
STATI = {"Go": ("confermato", "go"), "TBC": ("da confermare", "tbc"), "TBD": ("data indicativa", "tbd"),
         "Hold": ("sospeso", "tbd"), "In Flight": ("in volo", "go"), "Success": ("riuscito", "go")}
PAESI = {"People's Republic of China": "Cina", "Republic of Kazakhstan": "Kazakistan", "French Guiana": "Guyana francese",
         "New Zealand": "Nuova Zelanda", "India": "India", "Japan": "Giappone", "Russian Federation": "Russia", "USA": "USA"}
SAT_NOMI = {25544: "Stazione spaziale internazionale (ISS)", 48274: "Stazione spaziale cinese Tiangong",
            20580: "Telescopio spaziale Hubble", 44072: "PRISMA (ASI)"}


def prepara_lanci(raw: dict) -> dict:
    """Lanci di LL2 in italiano, raggruppati per mese, con date indicative riconosciute."""
    from datetime import datetime, timezone, timedelta
    from zoneinfo import ZoneInfo
    roma = ZoneInfo("Europe/Rome")
    adesso = datetime.now(timezone.utc) - timedelta(hours=3)
    mesi, prossimo = [], None
    for l in raw.get("lanci", []):
        d = datetime.fromisoformat(l["data"].replace("Z", "+00:00"))
        if d < adesso:
            continue
        stato, cls = STATI.get(l["stato"], (l["stato"], "tbd"))
        indicativa = l["stato"] == "TBD" or (d.hour == 0 and d.minute == 0 and l["stato"] != "Go")
        r = d.astimezone(roma)
        senza_data = indicativa and d.month == 12 and d.day == 31
        if senza_data:
            quando = "data da definire"
        elif indicativa:
            fine_mese = (d + timedelta(days=1)).day == 1
            quando = f"nel corso di {MESI[d.month-1]}" if fine_mese else f"non prima del {d.day} {MESI[d.month-1]}"
        else:
            quando = f"{GIORNI[r.weekday()]} {r.day} {MESI[r.month-1]}, ore {r:%H:%M}"
        base = l.get("base") or ""
        luogo = base.split(",")[0]
        paese = PAESI.get(base.split(", ")[-1].strip(), "") if "," in base else ""
        eu = l.get("operatore") in EUROPA_OP or any(b in base for b in EUROPA_BASE)
        ita = l.get("operatore") == "Avio S.p.A" or any(k in (l.get("missione") or "") for k in ("IRIDE", "COSMO", "PLATiNO", "ASI"))
        missione = (l.get("missione") or "").replace("Unknown Payload", "Missione non dichiarata").replace("TBD?", "").strip()
        item = {"missione": missione, "razzo": l.get("razzo") or "", "operatore": l.get("operatore") or "",
                "luogo": luogo + (f" ({paese})" if paese and paese not in luogo else ""), "quando": quando,
                "iso": l["data"], "esatta": not indicativa, "stato": stato, "cls": cls,
                "orbita": ORBITE.get(l.get("orbita") or "", ""), "eu": eu, "ita": ita}
        chiave = "Data ancora da definire" if senza_data else f"{MESI[d.month-1].capitalize()} {d.year}"
        if not mesi or mesi[-1]["nome"] != chiave:
            mesi.append({"nome": chiave, "lanci": []})
        mesi[-1]["lanci"].append(item)
        if prossimo is None and not indicativa and "non dichiarat" not in missione:
            prossimo = item
    agg = datetime.fromisoformat(raw.get("aggiornato", "2026-01-01T00:00Z").replace("Z", "+00:00")).astimezone(roma)
    n_eu = sum(1 for m in mesi for x in m["lanci"] if x["eu"])
    return {"mesi": mesi, "prossimo": prossimo, "n": sum(len(m["lanci"]) for m in mesi), "n_eu": n_eu,
            "aggiornato": f"{agg.day} {MESI[agg.month-1]} {agg.year}, ore {agg:%H:%M}"}


RADON_REGIONI = [("Media italiana", 70), ("Abruzzo", 60), ("Alto Adige", 70), ("Basilicata", 30), ("Calabria", 25),
    ("Campania", 95), ("Emilia-Romagna", 44), ("Friuli Venezia Giulia", 99), ("Lazio", 119), ("Liguria", 38),
    ("Lombardia", 111), ("Marche", 29), ("Molise", 43), ("Piemonte", 69), ("Puglia", 52), ("Sardegna", 64),
    ("Sicilia", 35), ("Toscana", 48), ("Trentino", 49), ("Umbria", 58), ("Valle d'Aosta", 44), ("Veneto", 58)]
ESAMI = [("Radiografia ai denti", 0.005), ("Radiografia al torace", 0.1), ("Mammografia", 0.21),
         ("TAC alla testa", 2), ("TAC al torace", 6.1), ("TAC ad addome e bacino", 7.7),
         ("Panoramica ai denti", 0.025), ("Radiografia alla colonna lombare", 1.4), ("TAC polmonare a basse dosi", 1.5)]


PAESI_EU = {"fr": "Francia", "es": "Spagna", "be": "Belgio", "ch": "Svizzera", "cz": "Repubblica Ceca", "sk": "Slovacchia",
            "hu": "Ungheria", "fi": "Finlandia", "se": "Svezia", "si": "Slovenia", "ro": "Romania", "bg": "Bulgaria",
            "nl": "Paesi Bassi", "uk": "Regno Unito", "de": "Germania", "it": "Italia"}
BANDIERE = {"fr": "🇫🇷", "es": "🇪🇸", "be": "🇧🇪", "ch": "🇨🇭", "cz": "🇨🇿", "sk": "🇸🇰", "hu": "🇭🇺", "fi": "🇫🇮", "se": "🇸🇪",
            "si": "🇸🇮", "ro": "🇷🇴", "bg": "🇧🇬", "nl": "🇳🇱", "uk": "🇬🇧", "de": "🇩🇪", "it": "🇮🇹"}
GRUPPI = [("nucleare", "Nucleare", "#B4321C"), ("gas", "Gas", "#C98A2B"), ("carbone", "Carbone e petrolio", "#5A544A"),
          ("idro", "Idroelettrico", "#2B5C8A"), ("eolico", "Eolico", "#7FA6C9"), ("solare", "Solare", "#E2B33C"),
          ("altro", "Biomasse e altro", "#2F5D50")]


def gruppo_fonte(nome: str) -> str:
    n = nome.lower()
    if "nuclear" in n: return "nucleare"
    if "gas" in n: return "gas"
    if "coal" in n or "lignite" in n or "oil" in n or "peat" in n: return "carbone"
    if "hydro" in n: return "idro"
    if "wind" in n: return "eolico"
    if "solar" in n: return "solare"
    return "altro"


def sparkline(vals: list, w: int = 120, h: int = 28) -> str:
    v = [x for x in vals if x is not None]
    if len(v) < 2 or max(v) <= 0:
        return ""
    lo, hi = 0, max(v) * 1.05
    rng = (hi - lo) or 1
    pts, n = [], len(vals) - 1
    for i, x in enumerate(vals):
        if x is None: continue
        pts.append(f"{i / n * w:.1f},{h - (x - lo) / rng * h:.1f}")
    return (f'<svg class="spark" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true">'
            f'<polyline points="{" ".join(pts)}" fill="none" stroke="#B4321C" stroke-width="1.6"/></svg>')


def prepara_europa(raw: dict) -> dict:
    from datetime import datetime, timezone
    from zoneinfo import ZoneInfo
    roma = ZoneInfo("Europe/Rome")
    paesi = []
    for p in raw.get("paesi", []):
        g = {k: 0 for k, _, _ in GRUPPI}
        for nome, mw in p.get("fonti", {}).items():
            g[gruppo_fonte(nome)] += mw
        tot = sum(g.values())
        if tot < 1000 or p["c"] not in PAESI_EU:  # dati incompleti (es. Regno Unito)
            continue
        t = datetime.fromtimestamp(p["t"], timezone.utc).astimezone(roma)
        paesi.append({"c": p["c"], "n": PAESI_EU.get(p["c"], p["c"].upper()), "f": BANDIERE.get(p["c"], ""),
                      "nuc": g["nucleare"], "tot": tot, "quota": round(g["nucleare"] / tot * 100),
                      "mix": [{"k": k, "n": n, "col": col, "mw": g[k], "pc": g[k] / tot * 100} for k, n, col in GRUPPI if g[k] > 0],
                      "ora": f"{t:%H:%M}", "spark": sparkline(p.get("nuc24", []))})
    paesi.sort(key=lambda x: -x["nuc"])
    con = [p for p in paesi if p["nuc"] > 0]
    senza = [p for p in paesi if p["nuc"] == 0]
    agg = datetime.fromisoformat(raw.get("aggiornato", "2026-01-01T00:00Z").replace("Z", "+00:00")).astimezone(roma)
    def gw(x): return f"{x / 1000:.1f}".replace(".", ",")
    for p in paesi:
        p["nuc_gw"], p["tot_gw"] = gw(p["nuc"]), gw(p["tot"])
    tot_nuc = sum(p["nuc"] for p in con)
    it = next((p for p in paesi if p["c"] == "it"), None)
    fr = next((p for p in paesi if p["c"] == "fr"), None)
    return {"con": con, "senza": senza, "tot_nuc_gw": gw(tot_nuc), "reattori_eq": round(tot_nuc / 1000),
            "it": it, "fr": fr, "gruppi": [{"n": n, "col": c} for _, n, c in GRUPPI],
            "aggiornato": f"{agg.day} {MESI[agg.month-1]} {agg.year}, ore {agg:%H:%M}", "ok": bool(paesi)}


def prepara_satelliti(raw: dict) -> dict:
    sat = []
    for x in raw.get("sat", []):
        nome = SAT_NOMI.get(x["id"])
        if not nome:
            n = x["nome"].upper()
            if n.startswith("CSG"):
                nome = "COSMO-SkyMed Seconda Generazione " + n.split("-")[-1].strip()
            elif n.startswith("COSMO"):
                nome = "COSMO-SkyMed " + n.split()[-1]
            else:
                nome = x["n"]
        breve = {25544: "ISS", 48274: "Tiangong", 20580: "Hubble"}.get(x["id"], nome)
        sat.append({**x, "n": nome, "b": breve})
    return {**raw, "sat": sat}


def load_foto() -> dict:
    p = SRC / "data" / "foto.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def thumb(url: str, width: int) -> str:
    """Le miniature di Commons hanno la larghezza nel nome: /1200px-File.jpg."""
    url = url.split("?", 1)[0]
    return re.sub(r"/\d+px-", f"/{width}px-", url, count=1)


def anteprima_mappa(centrali: list, spazio: list) -> str:
    """Anteprima SVG della mappa: i punti veri in proiezione equirettangolare (lat 75..-50)."""
    col = {"lancio": "#2F5D50", "sviluppo": "#C98A2B", "italia": "#2B5C8A"}
    out = ['<svg class="map-preview" viewBox="0 0 360 125" role="img" aria-label="Anteprima della mappa: centrali nucleari e basi spaziali nel mondo">',
           '<rect width="360" height="125" fill="#E9E2D3"/>']
    for lon in range(-150, 181, 30):
        out.append(f'<line x1="{lon+180}" y1="0" x2="{lon+180}" y2="125" stroke="#D6CDBB" stroke-width=".3"/>')
    for lat in (60, 30, 0, -30):
        out.append(f'<line x1="0" y1="{75-lat}" x2="360" y2="{75-lat}" stroke="#D6CDBB" stroke-width=".3"/>')
    for c in sorted(centrali, key=lambda c: -c["mw"]):
        r = max(0.9, min(3.2, (c["mw"] ** 0.5) / 28))
        out.append(f'<circle cx="{c["lon"]+180:.1f}" cy="{75-c["lat"]:.1f}" r="{r:.1f}" fill="#B4321C" fill-opacity=".55"/>')
    for p in spazio:
        out.append(f'<circle cx="{p["lon"]+180:.1f}" cy="{75-p["lat"]:.1f}" r="1.5" fill="{col[p["k"]]}" stroke="#F3EFE6" stroke-width=".4"/>')
    out.append("</svg>")
    return "".join(out)


FUTURE_URLS: set = set()


def unlink_future(html_body: str) -> str:
    """Toglie i link verso articoli programmati ma non ancora usciti (restano come testo)."""
    if not FUTURE_URLS:
        return html_body
    def repl(m):
        return m.group(2) if m.group(1) in FUTURE_URLS else m.group(0)
    return re.sub(r'<a href="(/[^"#]+/)"[^>]*>(.*?)</a>', repl, html_body)


def load_articles() -> list[dict]:
    foto = load_foto()
    articles = []
    for path in sorted((CONTENT / "articoli").glob("*.md")):
        meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
        if meta.get("draft") == "true":
            FUTURE_URLS.add(f"/{meta.get('category', '')}/{meta.get('slug', '')}/")
            continue
        if dt.date.fromisoformat(meta["date"]) > dt.date.today():
            # programmato: esce da solo con la ricostruzione quotidiana del sito
            cat_slug = meta.get("category", "")
            FUTURE_URLS.add(f"/{cat_slug}/{meta['slug']}/")
            continue
        html_body, toc = render_markdown(body)
        html_body = mark_external_links(html_body)
        cat = next(c for c in CONFIG["categories"] if c["slug"] == meta["category"])
        fmt = meta.get("format", "analisi")
        article = {
            **meta,
            "format": fmt,
            "format_name": FORMATS.get(fmt, fmt.capitalize()),
            "body": html_body,
            "toc": toc,
            "category_obj": cat,
            "url": f"/{cat['slug']}/{meta['slug']}/",
            "date_iso": iso(meta["date"]),
            "date_human": human_date(meta["date"]),
            "updated_iso": iso(meta.get("updated", meta["date"])),
            "updated_human": human_date(meta.get("updated", meta["date"])),
            "minutes": reading_time(body),
            "pillar": meta.get("pillar") == "true",
        }
        f = foto.get("articolo:" + meta["slug"])
        if f and "locale" in f:
            article["image"] = f["locale"]["1280"]
            article["image_small"] = f["locale"]["640"]
            article["credit"] = f
        articles.append(article)
    articles.sort(key=lambda a: a["date_iso"], reverse=True)
    published = {a["url"] for a in articles}
    sections = tuple(f"/{c['slug']}/" for c in CONFIG["categories"])
    def repl(m):
        url = m.group(1)
        if url.startswith(sections) and url.count("/") == 3 and url not in published:
            return m.group(2)  # articolo non (ancora) pubblicato: resta il testo, senza link
        return m.group(0)
    for a in articles:
        a["body"] = re.sub(r'<a href="(/[^"#]+/)"[^>]*>(.*?)</a>', repl, a["body"])
    return articles


def load_numeri() -> list[dict]:
    """Schede dati: ogni file è una scheda con tabella e fonte."""
    items = []
    folder = CONTENT / "numeri"
    if not folder.exists():
        return items
    for path in sorted(folder.glob("*.md")):
        meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
        if meta.get("draft") == "true":
            continue
        html_body, _ = render_markdown(body)
        items.append({**meta, "body": mark_external_links(html_body),
                      "url": f"/numeri/{meta['slug']}/",
                      "updated_human": human_date(meta["updated"]),
                      "updated_iso": iso(meta["updated"])})
    items.sort(key=lambda n: n["updated_iso"], reverse=True)
    return items


def load_rassegna() -> dict | None:
    """Rassegna quotidiana scritta da _src/rassegna.py (via GitHub Actions)."""
    path = CONTENT / "rassegna.json"
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    months = ["gen", "feb", "mar", "apr", "mag", "giu", "lug", "ago", "set", "ott", "nov", "dic"]

    def human(ts: str) -> str:
        t = dt.datetime.fromisoformat(ts).astimezone(dt.timezone(dt.timedelta(hours=2)))
        return f"{t.day} {months[t.month - 1]}, {t:%H:%M}"

    for sec in ("atomo", "orbita"):
        for it in data.get(sec, []):
            it["time_human"] = human(it["time"])
    data["updated_human"] = human(data["updated"])
    return data


def load_pages() -> list[dict]:
    pages = []
    for path in sorted((CONTENT / "pagine").glob("*.md")):
        meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
        html_body, _ = render_markdown(body)
        pages.append({**meta, "body": mark_external_links(html_body), "url": f"/{meta['slug']}/"})
    return pages


# ---------------------------------------------------------------- build
def build() -> None:
    clean_output()
    articles = load_articles()
    numeri = load_numeri()
    pages = load_pages()
    rassegna = load_rassegna()

    categories = []
    for c in CONFIG["categories"]:
        items = [a for a in articles if a["category"] == c["slug"]]
        categories.append({**c, "url": f"/{c['slug']}/", "articles": items,
                           "pillar": next((a for a in items if a["pillar"]), None)})

    punti = [a for a in articles if a["format"] == "punto"]
    dossier = [a for a in articles if a["format"] == "dossier"]
    spiegati = [a for a in articles if a["format"] == "spiegato"]

    base_ctx = {
        "site": CONFIG,
        "site_url": SITE_URL,
        "categories": categories,
        "year": dt.date.today().year,
        "build_date": dt.date.today().isoformat(),
    }

    # assets
    shutil.copytree(STATIC, ROOT / "assets")
    shutil.copytree(SRC / "data", ROOT / "assets" / "dati")

    # home
    write(ROOT / "index.html", env.get_template("home.html").render(
        **base_ctx, articles=articles, punto=punti[0] if punti else None,
        dossier=dossier[:2], spiegati=spiegati[:4], numeri=numeri[:4], rassegna=rassegna,
        page_url="/", title=CONFIG["title"], description=CONFIG["description"]))

    # categorie
    for c in categories:
        write(ROOT / c["slug"] / "index.html", env.get_template("category.html").render(
            **base_ctx, cat=c, page_url=c["url"],
            title=f"{c['name']} · {CONFIG['name']}", description=c["description"]))

    # raccolte per formato: /dossier/ e /il-punto/
    write(ROOT / "dossier" / "index.html", env.get_template("list.html").render(
        **base_ctx, items=dossier, page_url="/dossier/", heading="Dossier",
        lead="Un approfondimento al mese: chi, dove, quando e quanto costa. Fonti primarie, tabelle e grafici che puoi scaricare, non solo le conclusioni.",
        empty="Il primo Dossier è in lavorazione. Iscriviti alla newsletter per riceverlo appena esce.",
        title=f"Dossier · {CONFIG['name']}",
        description="I Dossier di Atomo e Orbita: approfondimenti mensili su nucleare e spazio con dati scaricabili."))
    write(ROOT / "il-punto" / "index.html", env.get_template("list.html").render(
        **base_ctx, items=punti, page_url="/il-punto/", heading="Il Punto",
        lead="L'analisi breve di ogni settimana: un tema di confine tra nucleare e spazio, la tesi in poche righe, i documenti per approfondire. È anche la nostra newsletter.",
        empty="Il primo Punto esce con il lancio del sito.",
        title=f"Il Punto · {CONFIG['name']}",
        description="Il Punto: l'analisi settimanale di Atomo e Orbita su nucleare e spazio."))

    # rassegna
    from urllib.parse import urlsplit
    raw = rassegna["sources"] if rassegna else [{"name": s, "url": u} for _, s, u, _ in FEEDS_FOR_PAGE]
    srcs = [{"name": r["name"], "url": f"{urlsplit(r['url']).scheme}://{urlsplit(r['url']).netloc}/"} for r in raw]
    write(ROOT / "rassegna" / "index.html", env.get_template("rassegna.html").render(
        **base_ctx, rassegna=rassegna, sources=srcs, page_url="/rassegna/",
        title=f"Rassegna · {CONFIG['name']}",
        description="Le notizie delle ultime 48 ore dalle fonti specialistiche su nucleare e spazio, aggiornate ogni mattina."))

    # mappa
    data_dir = SRC / "data"
    centrali = json.loads((data_dir / "centrali.json").read_text(encoding="utf-8"))["sites"]
    spazio = json.loads((data_dir / "spazio.json").read_text(encoding="utf-8"))["sites"]
    foto = load_foto()
    for s in centrali + spazio:
        f = foto.get(s["n"])
        if f and "locale" in f:
            s["f"] = {"u": f["locale"]["480"], "p": f["file"], "a": f["autore"], "l": f["licenza"]}
    write(ROOT / "mappa" / "index.html", env.get_template("mappa.html").render(
        **base_ctx, centrali=centrali, spazio=spazio, n_foto=sum(1 for s in centrali + spazio if 'f' in s), c_sites=len(centrali),
        c_reactors=sum(c["r"] for c in centrali), c_paesi=len({c["c"] for c in centrali}), c_gw=round(sum(c["mw"] for c in centrali)/1000), page_url="/mappa/",
        title=f"Mappa delle centrali nucleari nel mondo: interattiva e gratuita · {CONFIG['name']}",
        description="Mappa interattiva e gratuita delle centrali nucleari nel mondo: oltre 430 reattori in esercizio paese per paese, con foto, potenza e fonti. In più i cantieri, le basi spaziali e i siti nucleari italiani."))

    # miniere di uranio
    mn = json.loads((data_dir / "miniere.json").read_text(encoding="utf-8"))
    tot_n = sum(p[1] for p in mn["paesi"])
    top = sorted([s for s in mn["sites"] if s.get("p")], key=lambda s: -s["p"])[:10]
    write(ROOT / "miniere-uranio" / "index.html", env.get_template("miniere.html").render(
        **base_ctx, sites=mn["sites"], paesi=mn["paesi"], top=top, tot_n=tot_n, tot="{:,}".format(tot_n).replace(",", "."),
        quota_kz=round(mn["paesi"][0][1] * 100 / tot_n), quota3=round(sum(p[1] for p in mn["paesi"][:3]) * 100 / tot_n),
        aggiornato=mn["aggiornato"], page_url="/miniere-uranio/",
        title=f"Mappa delle miniere di uranio nel mondo: chi lo produce · {CONFIG['name']}",
        description="Da dove viene l'uranio delle centrali? La mappa delle miniere di uranio nel mondo, la produzione paese per paese, le miniere europee chiuse e i giacimenti italiani di Novazza e Val Vedello."))

    # cantieri: reattori in costruzione
    cant = json.loads((data_dir / "cantieri.json").read_text(encoding="utf-8"))["sites"]
    for s in cant:  # il link alla scheda compare solo dal giorno in cui la scheda esce
        if s.get("ld") and dt.date.fromisoformat(s["ld"]) > dt.date.today():
            s.pop("l", None)
    ordine_paesi = {}
    for s in cant:
        ordine_paesi[s["c"]] = ordine_paesi.get(s["c"], 0) + s["r"]
    cant_tab = sorted(cant, key=lambda s: (-ordine_paesi[s["c"]], s["c"], -s["r"], s["n"]))
    per_origine = {k: 0 for k in ("cina", "russia", "corea", "occidente", "nazionale")}
    anni_c = {}
    for s in cant:
        per_origine[s["o"]] += s["r"]
        for u in s["u"]:
            if isinstance(u["y"], int):
                anni_c[u["y"]] = anni_c.get(u["y"], 0) + 1
    anni = [{"y": y, "n": anni_c[y]} for y in sorted(anni_c)]
    write(ROOT / "centrali-nucleari-in-costruzione" / "index.html", env.get_template("cantieri.html").render(
        **base_ctx, siti=cant_tab, c_reactors=sum(s["r"] for s in cant), c_sites=len(cant), c_paesi=len(ordine_paesi),
        c_cina=ordine_paesi.get("Cina", 0), per_origine=per_origine, anni=anni, max_anno=max(a["n"] for a in anni),
        c_sospesi=sum(1 for s in cant for u in s["u"] if u["y"] == "sospeso"), page_url="/centrali-nucleari-in-costruzione/",
        title=f"Centrali nucleari in costruzione nel mondo: la mappa · {CONFIG['name']}",
        description="Mappa interattiva dei reattori nucleari in costruzione nel mondo: dove sono i cantieri, chi li progetta (Cina, Russia, Corea, Europa) e quando entrano in funzione."))

    # strumenti: hub, satelliti in diretta, prossimi lanci
    eu_file = data_dir / "europa.json"
    europa = prepara_europa(json.loads(eu_file.read_text(encoding="utf-8")) if eu_file.exists() else {})
    write(ROOT / "nucleare-europa" / "index.html", env.get_template("europa.html").render(
        **base_ctx, eu=europa, page_url="/nucleare-europa/",
        title=f"Nucleare in Europa adesso: quanta elettricità producono le centrali · {CONFIG['name']}",
        description="Quanta elettricità producono in questo momento le centrali nucleari di Francia, Spagna, Svizzera e degli altri paesi europei, e com'è fatto il mix elettrico italiano. Dati aggiornati più volte al giorno."))
    sat = prepara_satelliti(json.loads((data_dir / "satelliti.json").read_text(encoding="utf-8")))
    lanci = prepara_lanci(json.loads((data_dir / "lanci.json").read_text(encoding="utf-8")))
    write(ROOT / "strumenti" / "index.html", env.get_template("strumenti.html").render(
        **base_ctx, cant_n=sum(s["r"] for s in cant), cant_cina=ordine_paesi.get("Cina", 0), anteprima=anteprima_mappa(centrali, spazio), lanci=lanci, sat=sat, eu=europa, page_url="/strumenti/",
        title=f"Strumenti: mappa nucleare, radiazioni, satelliti in diretta e lanci · {CONFIG['name']}",
        description="Strumenti gratuiti di Atomo e Orbita: la mappa delle centrali nucleari, dove si trovano ora la ISS e i satelliti italiani, il calendario dei prossimi lanci spaziali."))
    write(ROOT / "satelliti" / "index.html", env.get_template("satelliti.html").render(
        **base_ctx, sat=sat, page_url="/satelliti/",
        title=f"Dove si trova ora la ISS? Satelliti in diretta sulla mappa · {CONFIG['name']}",
        description="La posizione in tempo reale della Stazione spaziale internazionale, di Tiangong, di Hubble e dei satelliti italiani COSMO-SkyMed e PRISMA, calcolata dai dati orbitali aggiornati ogni giorno."))
    write(ROOT / "lanci" / "index.html", env.get_template("lanci.html").render(
        **base_ctx, lanci=lanci, page_url="/lanci/",
        title=f"Prossimi lanci spaziali: calendario con orari italiani · {CONFIG['name']}",
        description="Il calendario dei prossimi lanci spaziali nel mondo con data e ora italiana, razzo, base e missione. In evidenza i lanci europei e italiani. Aggiornato ogni giorno."))

    write(ROOT / "guida" / "index.html", env.get_template("guida.html").render(
        **base_ctx, page_url="/guida/",
        title=f"Nucleare e spazio, spiegati bene: la guida gratuita per studenti · {CONFIG['name']}",
        description="Guida gratuita in PDF per le superiori e l'università: atomo, centrali, scorie, SMR, orbite, satelliti e l'Italia nello spazio, con otto percorsi per la tesina e la maturità."))
    write(ROOT / "scuola" / "index.html", env.get_template("scuola.html").render(
        **base_ctx, page_url="/scuola/", ep2_live=dt.date.today() >= dt.date(2026, 12, 17),
        title=f"Tomo e Orbi: fumetti gratis su nucleare e spazio per la scuola media · {CONFIG['name']}",
        description="Fumetti gratuiti per la scuola media su atomi, energia nucleare e satelliti, con giochi per i ragazzi e una scheda per l'insegnante. PDF da stampare, senza registrazione."))
    regioni = [{"n": n, "bq": b, "c": re.sub(r"[^a-z]", "", n.lower())[:6]} for n, b in RADON_REGIONI]
    write(ROOT / "radiazioni" / "index.html", env.get_template("radiazioni.html").render(
        **base_ctx, regioni=regioni, esami=[{"n": n, "d": d} for n, d in ESAMI], page_url="/radiazioni/",
        title=f"Calcolatore di radiazioni: quante ne prendi in un anno? · {CONFIG['name']}",
        description="Calcola la tua dose annua di radiazioni: radon in casa, altitudine, voli, radiografie e TAC. Confrontala con chi lavora in una centrale nucleare. E le radiazioni del cellulare? Gratuito, con fonti ISPRA, UNSCEAR e RSNA."))

    # ricerca interna: indice JSON letto da /cerca/ nel browser, nessun servizio esterno
    def plain(h: str, n: int = 4000) -> str:
        t = re.sub(r"<[^>]+>", " ", h)
        return re.sub(r"\s+", " ", html.unescape(t)).strip()[:n]
    idx = []
    for a in articles:
        idx.append({"t": a["title"], "u": a["url"], "k": f"{a['format_name']} · {a['category_obj']['name']}",
                    "d": a["description"], "x": plain(a["body"], 20000), "w": 3})
    for n in numeri:
        idx.append({"t": n["title"], "u": n["url"], "k": "Numeri", "d": n.get("description", ""), "x": plain(n["body"]), "w": 3})
    for p in pages:
        if p["slug"] in ("grazie", "benvenuto"):
            continue
        idx.append({"t": p["title"], "u": p["url"], "k": "Pagina", "d": p.get("description", ""), "x": plain(p["body"], 1500), "w": 2})
        if p["slug"] == "glossario":
            for m in re.finditer(r"<strong>([^<]+)</strong>\s*[–-]\s*(.+?)</p>", p["body"]):
                idx.append({"t": html.unescape(m.group(1)), "u": "/glossario/", "k": "Glossario",
                            "d": plain(m.group(2), 220), "x": "", "w": 2})
    idx.append({"t": "Satelliti in diretta: dove si trova ora la ISS", "u": "/satelliti/", "k": "Strumenti",
                "d": "Posizione in tempo reale di ISS, Tiangong, Hubble e dei satelliti italiani COSMO-SkyMed e PRISMA.", "x": "satellite iss stazione spaziale tracker tempo reale", "w": 3})
    idx.append({"t": "Nucleare e spazio, spiegati bene: guida per studenti", "u": "/guida/", "k": "Scuola",
                "d": "Guida gratuita in PDF per le superiori: nucleare, spazio e percorsi per la tesina.", "x": "guida studenti tesina maturità pdf ebook", "w": 3})
    idx.append({"t": "Tomo e Orbi: fumetti per la scuola", "u": "/scuola/", "k": "Scuola",
                "d": "Fumetti gratuiti per la scuola media su atomi e satelliti, con giochi e scheda per l'insegnante.", "x": "fumetto scuola media insegnanti didattica atomo fissione reazione a catena", "w": 3})
    idx.append({"t": "Centrali nucleari in costruzione nel mondo: la mappa", "u": "/centrali-nucleari-in-costruzione/", "k": "Mappa",
                "d": "Dove si costruiscono i nuovi reattori nucleari, chi li progetta e quando entrano in funzione.", "x": "cantieri nuovi reattori costruzione cina russia rosatom hinkley paks akkuyu", "w": 3})
    idx.append({"t": "Nucleare in Europa adesso", "u": "/nucleare-europa/", "k": "Strumenti",
                "d": "Quanta elettricità producono in questo momento le centrali nucleari europee, paese per paese, e il mix elettrico italiano.", "x": "produzione elettrica francia mix energetico tempo reale", "w": 3})
    idx.append({"t": "Calcolatore di radiazioni: quante ne prendi in un anno", "u": "/radiazioni/", "k": "Strumenti",
                "d": "Dose annua stimata da radon, raggi cosmici, voli ed esami medici, confrontata con chi lavora in una centrale.", "x": "radiazioni dose millisievert radon tac radiografia", "w": 3})
    idx.append({"t": "Tipi di reattori nucleari", "u": "/tipi-reattori/", "k": "Strumenti",
                "d": "Tutti i tipi di reattori: PWR, BWR, CANDU, a gas, RBMK, veloci al sodio e al piombo, sali fusi, alta temperatura, SMR.", "x": "tipi reattori nucleari pwr bwr phwr candu rbmk vver epr sodio piombo sali fusi htgr generation iv quarta generazione", "w": 2})
    idx.append({"t": "Chi è chi nel nucleare italiano", "u": "/chi-e-chi-nucleare/", "k": "Strumenti",
                "d": "Enti, aziende, ricerca e associazioni del nucleare in Italia, divisi per ruolo, con una scheda e la fonte per ognuno.", "x": "aziende nucleari italiane filiera sogin nucleco nuclitalia edison newcleo ansaldo nucleare enea isin walter tosto simic asg westinghouse", "w": 2})
    idx.append({"t": "Chi è chi nello spazio italiano", "u": "/chi-e-chi-spazio/", "k": "Strumenti",
                "d": "Agenzie, grandi gruppi, nuove aziende dei satelliti, programmi e astronauti dello spazio italiano, con una scheda e la fonte per ognuno.", "x": "aziende spaziali italiane asi leonardo thales alenia space telespazio avio vega argotec ohb sitael d-orbit space industries leaf space iride cosmo-skymed parmitano cristoforetti", "w": 2})
    idx.append({"t": "Come si legge la dichiarazione ambientale di una ex centrale nucleare", "u": "/dichiarazione-ambientale/", "k": "Strumenti",
                "d": "Guida pratica ai documenti ambientali Sogin: formula di scarico, rifiuti radioattivi, controlli, trappole. Esempio Caorso 2026.", "x": "dichiarazione ambientale emas sogin caorso trino saluggia scarichi rifiuti radioattivi", "w": 2})
    idx.append({"t": "Prossimi lanci spaziali", "u": "/lanci/", "k": "Strumenti",
                "d": "Calendario dei prossimi lanci con orario italiano, in evidenza quelli europei e italiani.", "x": "lanci razzi calendario falcon ariane vega", "w": 3})
    idx.append({"t": "Mappa delle miniere di uranio nel mondo", "u": "/miniere-uranio/", "k": "Mappa",
                "d": "Dove si estrae l'uranio: Kazakhstan, Canada, Namibia, le miniere europee chiuse e i giacimenti italiani.", "x": "miniere uranio giacimenti kazakhstan canada namibia novazza val vedello yellowcake estrazione", "w": 3})
    idx.append({"t": "Mappa delle centrali nucleari e delle basi spaziali", "u": "/mappa/", "k": "Mappa",
                "d": "Le centrali nucleari in funzione nel mondo, le basi di lancio e i siti spaziali italiani.", "x": "", "w": 3})
    for c in centrali:
        idx.append({"t": f"{c['n']} ({c['c']})", "u": "/mappa/", "k": "Centrale nucleare sulla mappa",
                    "d": f"{c['r']} reattori, {c['mw']} MWe", "x": "", "w": 1})
    for sp in spazio:
        idx.append({"t": f"{sp['n']} ({sp['c']})", "u": "/mappa/", "k": "Sito spaziale sulla mappa", "d": sp["d"], "x": "", "w": 1})
    (ROOT / "assets" / "cerca.json").write_text(json.dumps(idx, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    write(ROOT / "cerca" / "index.html", env.get_template("cerca.html").render(
        **base_ctx, page_url="/cerca/", title=f"Cerca · {CONFIG['name']}",
        description="Cerca negli articoli, nel glossario, nelle schede e nella mappa di Atomo e Orbita."))

    # numeri
    write(ROOT / "numeri" / "index.html", env.get_template("numeri.html").render(
        **base_ctx, numeri=numeri, anteprima=anteprima_mappa(centrali, spazio), page_url="/numeri/",
        title=f"Numeri · {CONFIG['name']}",
        description="Schede dati aggiornate su nucleare e spazio: reattori, lanci, progetti, aziende. Sempre con la fonte."))
    for n in numeri:
        write(ROOT / "numeri" / n["slug"] / "index.html", env.get_template("numero.html").render(
            **base_ctx, n=n, page_url=n["url"],
            title=f"{n['title']} · Numeri · {CONFIG['name']}", description=n.get("description", "")))

    # articoli
    for a in articles:
        serie = []
        if a.get("serie"):
            serie = sorted([x for x in articles if x.get("serie") == a["serie"]], key=lambda x: int(x.get("ordine", 99)))
        related = [x for x in articles if x["category"] == a["category"] and x is not a and x not in serie][:4]
        write(ROOT / a["category"] / a["slug"] / "index.html", env.get_template("article.html").render(
            **base_ctx, a=a, related=related, serie=serie, page_url=a["url"],
            title=f"{a['title']} · {CONFIG['name']}", description=a["description"]))

    # pagine fisse
    for p in pages:
        write(ROOT / p["slug"] / "index.html", env.get_template("page.html").render(
            **base_ctx, p=p, page_url=p["url"],
            title=f"{p['title']} · {CONFIG['name']}", description=p.get("description", "")))

    # 404
    write(ROOT / "404.html", env.get_template("404.html").render(
        **base_ctx, page_url="/404.html", title=f"Pagina non trovata · {CONFIG['name']}",
        description=""))

    # sitemap, robots, feed
    urls = (["/", "/dossier/", "/il-punto/", "/numeri/", "/rassegna/", "/mappa/", "/miniere-uranio/", "/centrali-nucleari-in-costruzione/", "/strumenti/", "/satelliti/", "/lanci/", "/radiazioni/", "/nucleare-europa/", "/scuola/", "/guida/"] + [c["url"] for c in categories]
            + [a["url"] for a in articles] + [n["url"] for n in numeri] + [p["url"] for p in pages])
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        last = next((a["updated_iso"] for a in articles if a["url"] == u), base_ctx["build_date"])
        sitemap.append(f"  <url><loc>{SITE_URL}{u}</loc><lastmod>{last}</lastmod></url>")
    sitemap.append("</urlset>")
    write(ROOT / "sitemap.xml", "\n".join(sitemap))
    # sitemap per Google News: articoli degli ultimi 2 giorni
    news = ['<?xml version="1.0" encoding="UTF-8"?>',
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">']
    limite = dt.date.today() - dt.timedelta(days=2)
    for a in articles:
        if dt.date.fromisoformat(a["date_iso"][:10]) >= limite:
            news.append(f"  <url><loc>{SITE_URL}{a['url']}</loc><news:news><news:publication><news:name>Atomo e Orbita</news:name><news:language>it</news:language></news:publication><news:publication_date>{a['date_iso'][:10]}</news:publication_date><news:title>{html.escape(a["title"])}</news:title></news:news></url>")
    news.append("</urlset>")
    write(ROOT / "sitemap-news.xml", "\n".join(news))
    write(ROOT / "robots.txt", f"User-agent: *\nAllow: /\nDisallow: /_src/\nSitemap: {SITE_URL}/sitemap.xml\nSitemap: {SITE_URL}/sitemap-news.xml\n")

    feed = ['<?xml version="1.0" encoding="UTF-8"?>',
            '<rss version="2.0"><channel>',
            f"<title>{html.escape(CONFIG['name'])}</title>",
            f"<link>{SITE_URL}/</link>",
            f"<description>{html.escape(CONFIG['description'])}</description>",
            "<language>it-it</language>"]
    for a in articles[:20]:
        feed.append("<item>"
                    f"<title>{html.escape(a['title'])}</title>"
                    f"<link>{SITE_URL}{a['url']}</link>"
                    f"<guid>{SITE_URL}{a['url']}</guid>"
                    f"<pubDate>{dt.datetime.fromisoformat(a['date_iso']).strftime('%a, %d %b %Y 08:00:00 +0100')}</pubDate>"
                    f"<description>{html.escape(a['description'])}</description>"
                    "</item>")
    feed.append("</channel></rss>")
    write(ROOT / "feed.xml", "\n".join(feed))

    # .htaccess: protegge i sorgenti, pagina 404, compressione e cache
    write(ROOT / ".htaccess", "\n".join([
        "RedirectMatch 404 ^/_src/",
        "ErrorDocument 404 /404.html",
        "AddDefaultCharset UTF-8",
        "<IfModule mod_deflate.c>",
        "  AddOutputFilterByType DEFLATE text/html text/css application/javascript application/json image/svg+xml application/xml",
        "</IfModule>",
        "<IfModule mod_expires.c>",
        "  ExpiresActive On",
        "  ExpiresByType text/css \"access plus 7 days\"",
        "  ExpiresByType image/svg+xml \"access plus 30 days\"",
        "  ExpiresByType image/png \"access plus 30 days\"",
        "  ExpiresByType image/webp \"access plus 30 days\"",
        "</IfModule>",
        "",
    ]))

    print(f"Sito generato: {len(articles)} articoli, {len(numeri)} schede Numeri, {len(pages)} pagine.")


if __name__ == "__main__":
    build()
