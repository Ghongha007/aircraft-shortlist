#!/usr/bin/env python3
"""Polite Wikimedia Commons collector for aircraft reference photos.

Usage: collect.py resolve   -> resolve categories only (writes resolved.json in scratch)
       collect.py run       -> full collection (resumable)
"""
import json, os, re, sys, time, random, html, hashlib, urllib.request, urllib.parse, urllib.error

ROOT = os.getcwd()   # run from the working folder
PHOTOS = os.path.join(ROOT, "photos")
MANIFEST = os.path.join(PHOTOS, "manifest.json")
SCRATCH = os.path.join(ROOT, "work")
CACHE = os.path.join(SCRATCH, "apicache")
RESOLVED = os.path.join(SCRATCH, "resolved.json")
OVERRIDES = os.path.join(ROOT, "overrides.json")
API = "https://commons.wikimedia.org/w/api.php"
UA = "aircraft-reference-builder/0.1 (research script; python-urllib)"
API_GAP = 3.0
DL_GAP = 1.1
TARGET = 40
MAX_LIST_CALLS = 10
MAX_FILE_CATS = 24
os.makedirs(CACHE, exist_ok=True)

_last_api = 0.0
_last_dl = 0.0


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def http_get(url, gap_attr):
    global _last_api, _last_dl
    while True:
        last = _last_api if gap_attr == "api" else _last_dl
        gap = API_GAP if gap_attr == "api" else DL_GAP
        wait = last + gap - time.time()
        if wait > 0:
            time.sleep(wait)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            if gap_attr == "api":
                _last_api = time.time()
            else:
                _last_dl = time.time()
            return data
        except urllib.error.HTTPError as e:
            if gap_attr == "api":
                _last_api = time.time()
            else:
                _last_dl = time.time()
            if e.code in (429, 503, 502, 504):
                ra = e.headers.get("Retry-After")
                try:
                    w = int(ra)
                except Exception:
                    w = 60
                log(f"HTTP {e.code}; waiting {w}s")
                time.sleep(max(w, 5))
                continue
            raise
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            log("network error", e, "- waiting 60s")
            time.sleep(60)


def api(params):
    p = dict(params)
    p.update({"format": "json", "formatversion": "2", "maxlag": "5"})
    q = urllib.parse.urlencode(sorted(p.items()))
    key = hashlib.sha1(q.encode()).hexdigest()
    cf = os.path.join(CACHE, key + ".json")
    if os.path.exists(cf):
        with open(cf) as f:
            return json.load(f)
    while True:
        raw = http_get(API + "?" + q, "api")
        d = json.loads(raw)
        if "error" in d and d["error"].get("code") == "maxlag":
            log("maxlag; waiting 60s")
            time.sleep(60)
            continue
        if "error" in d:
            log("API error", d["error"])
        break
    with open(cf, "w") as f:
        json.dump(d, f)
    return d


# ---------------------------------------------------------------- tokens
TOKENS = {
    "F-16": ["F-16"], "F-15": ["F-15"], "F-22": ["F-22"], "F-35": ["F-35"],
    "F/A-18": ["F/A-18", "FA-18", "F-18", "A-18"], "A-10": ["A-10"], "F-14": ["F-14"],
    "Harrier II": ["AV-8B", "TAV-8B", "EAV-8B"], "Super Tucano": ["A-29", "EMB-314"],
    "MiG-21": ["MiG-21"], "MiG-29": ["MiG-29"], "MiG-31": ["MiG-31"], "Su-24": ["Su-24"],
    "Su-25": ["Su-25", "Su-28", "Su-39"], "Su-27": ["Su-27"], "J-10": ["J-10"],
    "JF-17": ["JF-17", "FC-1"], "B-1B": ["B-1"], "B-2": ["B-2"], "B-52": ["B-52"],
    "Tu-22M": ["Tu-22M"], "Tu-95": ["Tu-95"], "Tu-160": ["Tu-160"], "C-130": ["C-130"],
    "C-17": ["C-17"], "C-5": ["C-5"], "An-12": ["An-12"], "An-26": ["An-26"],
    "An-124": ["An-124"], "Il-76": ["Il-76", "Il-78"], "MQ-1": ["MQ-1"], "MQ-9": ["MQ-9"],
    "RQ-4": ["RQ-4"], "AH-64": ["AH-64"], "AH-1": ["AH-1"],
    "UH-60": ["UH-60", "HH-60", "MH-60", "SH-60", "S-70", "VH-60", "EH-60"],
    "CH-47": ["CH-47", "MH-47"], "NH90": ["NH90", "NH-90"], "Tiger": ["EC-665"],
    "Mi-8/17": ["Mi-8", "Mi-17", "Mi-171", "Mi-172"], "Mi-24": ["Mi-24", "Mi-25", "Mi-35"],
    "Mi-26": ["Mi-26"], "Mi-28": ["Mi-28"], "Ka-52": ["Ka-52", "Ka-50"],
    "V-22": ["V-22", "MV-22", "CV-22"], "Su-34": ["Su-34", "Su-32"], "Su-35": ["Su-35"],
    "Su-57": ["Su-57", "T-50"], "J-20": ["J-20"], "E-3": ["E-3"],
    "Typhoon": ["EF-2000", "TYPHOON"], "Rafale": ["RAFALE"], "Gripen": ["JAS-39", "GRIPEN"],
    "Mirage 2000": ["MIRAGE"], "Tornado": ["TORNADO"], "Hawk": ["HAWK"], "Tejas": ["TEJAS"],
    "Bayraktar TB2": ["TB2"], "Shahed-136": ["SHAHED"], "Wing Loong II": ["GJ-2"],
}
AC_PREFIX = {"F", "A", "B", "C", "E", "KC", "EC", "RC", "MQ", "RQ", "AH", "UH", "CH", "MH", "HH",
             "SH", "AV", "EA", "FA", "T", "Su", "MiG", "Mi", "Ka", "Tu", "An", "Il", "J", "JF", "JH",
             "H", "Y", "KJ", "Yak", "L", "P", "S", "AC", "HC", "WC", "OC", "TC", "NC", "EF", "RF",
             "TF", "CF", "YF", "X", "OA", "TA", "EB", "NB", "KA", "Be", "Z", "WZ", "GJ", "CH", "TB",
             "Il", "VH", "EH", "TAV", "EAV", "TH", "AB", "FB", "JL", "Q", "H", "IL", "SU", "MIG"}
DESIG_RE = re.compile(r"(?<![A-Za-z0-9])((?:[A-Z][A-Za-z]{0,3})(?:/[A-Z]{1,2})?-\d{1,3}(?![0-9])[A-Z]*)")


def tok_match(desig, tokens):
    d = desig.upper().replace("/", "")
    for t in tokens:
        tt = t.upper().replace("/", "")
        if re.search(re.escape(tt) + r"(?!\d)", d):
            return True
    return False


def foreign_designation(name, tokens):
    """True if name mentions an aircraft designation that is not this type."""
    if not tokens:
        return False
    found = []
    for m in DESIG_RE.finditer(name):
        des = m.group(1)
        pre = des.split("-")[0].split("/")[0]
        if pre in AC_PREFIX or pre.upper() in {p.upper() for p in AC_PREFIX}:
            found.append(des)
    if not found:
        return False
    return not any(tok_match(d, tokens) for d in found)


BAD_CAT = re.compile(r"\b(cockpits?|engines?|models?|miniatures?|drawings?|diagrams?|interiors?|"
                     r"crash(es)?|wreck(s|age)?|accidents?|incidents?|weapons?|armament|munitions|missiles?|bombs?|"
                     r"insignia|logos?|maps?|nose art|art|artworks?|toys?|stamps?|patch(es)?|videos?|3d|"
                     r"renders?|renderings?|simulators?|mock-?ups?|replicas?|documents?|pilots?|crews?|people|"
                     r"maintenance|details?|landing gear|undercarriage|canopy|canopies|tails?|exhausts?|radars?|"
                     r"seats?|nozzles?|manuals?|posters?|paintings?|coins?|lego|kits?|line art|"
                     r"fins?|fuselages?|propellers?|rotors?|cabins?|cargo holds?|parts|components|"
                     r"assembly|production|factory|manufacturing|patents?|schemes?|illustrations?|"
                     r"in fiction|in culture|in popular culture|memorials?|gate guards?|"
                     r"sounds?|audio|animations?|screenshots?|games?|film|movies?|"
                     r"ejection|instruments?|avionics|hud|helmets?|uniforms?|badges?|emblems?|"
                     r"loading|unloading|passengers?|paratroopers?|airdrops?|"
                     r"cutaways?|silhouettes?|plans?|blueprints?|sketches|cartoons?|postcards?|"
                     r"stencils?|markings|liveries|colour schemes|color schemes|"
                     r"hangars?|shelters?|ground equipment|tow tractors?|ammunition|aircrew|personnel|airmen|soldiers|"
                     r"ceremon(y|ies)|signings?|visits?|disasters?|collisions?|coalition|other subjects|"
                     r"prototypes?|F-16XL|keychains?|souvenirs?|memorials?|funerals?|politicians|"
                     r"targets?|drones?|tankers?|refuell?ing|formation with|logbooks?|flight suits?|"
                     r"shot down|losses|destroyed|damaged|captured|trophies)\b", re.I)
BAD_FILE = re.compile(r"\b(cockpit|engine|model|miniature|drawing|diagram|interior|weapon|insignia|logo|"
                      r"map|toy|stamp|patch|3d|render|rendering|simulator|mock-?up|replica|scale|"
                      r"profile|silhouette|cutaway|blueprint|sketch|poster|painting|kit|lego|diorama|"
                      r"seat|nozzle|landing gear|undercarriage|canopy|helmet|instrument panel|hud|"
                      r"plan view|line drawing|schematic|screenshot|frame from|still from|"
                      r"airfix|revell|hasegawa|tamiya|italeri|zvezda|1[:-]48|1[:-]72|1[:-]32|1[:-]144|keychain|memorandum|letter|signing|portrait|wreckage|wreck|crash|"
                      r"collision|pilots?|airm[ae]n|crew chief|maintainers?|loadmaster|souvenir|ceremony)\b", re.I)


def strip_html(s):
    if not s:
        return ""
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def licence_ok(ls):
    l = (ls or "").strip().lower()
    if not l:
        return False
    if re.search(r"\b(nc|nd)\b", l) or "noncommercial" in l or "no deriv" in l:
        return False
    if l.startswith("public domain") or l.startswith("pd") or "cc0" in l or "cc-zero" in l or "cc zero" in l:
        return True
    if re.match(r"cc[ -]by(?:[ -]sa)?(?:[ -]\d|\b)", l):
        return True
    if l.startswith("ogl") or "open government licence" in l or "open government license" in l:
        return True
    return False


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


NICK = {
    "F-16": ["F-16", "F16", "Fighting Falcon", "Viper"], "F-15": ["F-15", "F15", "Eagle"],
    "F-22": ["F-22", "Raptor"], "F-35": ["F-35", "Lightning II"], "F/A-18": ["F/A-18", "F-18", "CF-18", "EF-18", "Hornet"],
    "A-10": ["A-10", "Thunderbolt", "Warthog"], "F-14": ["F-14", "Tomcat"], "Typhoon": ["Typhoon", "Eurofighter"],
    "Rafale": ["Rafale"], "Gripen": ["Gripen", "39"], "Mirage 2000": ["Mirage 2000", "Mirage"], "Tornado": ["Tornado"],
    "Hawk": ["Hawk"], "Harrier II": ["AV-8", "Harrier"], "Super Tucano": ["Tucano", "A-29", "EMB 314"],
    "MiG-21": ["MiG-21"], "MiG-29": ["MiG-29"], "MiG-31": ["MiG-31"], "Su-24": ["Su-24"], "Su-25": ["Su-25", "Su-39"],
    "Su-27": ["Su-27"], "J-10": ["J-10"], "JF-17": ["JF-17", "FC-1"], "B-1B": ["B-1", "Lancer"], "B-2": ["B-2", "Spirit"],
    "B-52": ["B-52", "Stratofortress"], "Tu-22M": ["Tu-22M"], "Tu-95": ["Tu-95"], "Tu-160": ["Tu-160"],
    "C-130": ["C-130", "Hercules"], "C-17": ["C-17", "Globemaster"], "C-5": ["C-5", "Galaxy"], "An-12": ["An-12"],
    "An-26": ["An-26"], "An-124": ["An-124", "Ruslan"], "Il-76": ["Il-76", "Il-78"], "MQ-1": ["MQ-1", "Predator", "Gray Eagle"],
    "MQ-9": ["MQ-9", "Reaper", "Predator B"], "RQ-4": ["RQ-4", "Global Hawk", "Triton", "MQ-4C"], "AH-64": ["AH-64", "Apache"],
    "AH-1": ["AH-1", "Cobra", "Viper", "SuperCobra"], "UH-60": ["UH-60", "HH-60", "MH-60", "SH-60", "S-70", "Black Hawk", "Blackhawk", "Seahawk"],
    "CH-47": ["CH-47", "MH-47", "Chinook"], "NH90": ["NH90", "NH-90"], "Tiger": ["Tiger"], "Mi-8/17": ["Mi-8", "Mi-17", "Mi-171", "Mi-172"],
    "Mi-24": ["Mi-24", "Mi-25", "Mi-35"], "Mi-26": ["Mi-26"], "Mi-28": ["Mi-28"], "Ka-52": ["Ka-52", "Ka-50"],
    "V-22": ["V-22", "Osprey"], "Su-34": ["Su-34"], "Su-35": ["Su-35"], "Su-57": ["Su-57", "T-50", "PAK FA"], "J-20": ["J-20"],
    "Tejas": ["Tejas", "LCA"], "Bayraktar TB2": ["TB2", "Bayraktar"], "Shahed-136": ["Shahed", "Geran"],
    "Wing Loong II": ["Wing Loong"], "E-3": ["E-3", "Sentry", "AWACS"],
}


def relevant(name, short):
    """Subcategory must name the type, or be an individual-airframe category."""
    n = name.lower().replace("-", " ").replace("/", " ")
    for k in NICK.get(short, [short]):
        kk = k.lower().replace("-", " ").replace("/", " ")
        if re.search(r"(?<![a-z0-9])" + re.escape(kk) + r"(?![0-9])", n):
            return True
    if "(aircraft)" in name.lower() or "(airframe)" in name.lower() or name.lower().startswith("aircraft registered"):
        return True
    return False


# ---------------------------------------------------------------- category resolution
REDIR_RE = re.compile(r"\{\{\s*(?:category[ _]redirect|cat[ _]?redirect|categoryredirect|seecat|"
                      r"category-redirect|cr)\s*\|\s*(?:1=)?\s*([^}|\n]+)", re.I)


def cat_info(title):
    d = api({"action": "query", "titles": title, "prop": "categoryinfo|revisions",
             "rvprop": "content", "rvslots": "main", "redirects": "1"})
    pages = d.get("query", {}).get("pages", [])
    if not pages:
        return None
    p = pages[0]
    if p.get("missing"):
        return {"title": p.get("title", title), "missing": True}
    content = ""
    try:
        content = p["revisions"][0]["slots"]["main"]["content"]
    except Exception:
        pass
    ci = p.get("categoryinfo", {})
    return {"title": p["title"], "missing": False, "files": ci.get("files", 0),
            "subcats": ci.get("subcats", 0), "size": ci.get("size", 0), "content": content}


def resolve(short, suggested, tokens):
    title = "Category:" + suggested
    trail = []
    for _ in range(4):
        info = cat_info(title)
        trail.append(title)
        if info is None:
            break
        if info["missing"]:
            break
        m = REDIR_RE.search(info["content"] or "")
        if m:
            tgt = m.group(1).strip()
            if not tgt.lower().startswith("category:"):
                tgt = "Category:" + tgt
            title = tgt
            continue
        if info["size"] > 0:
            return info["title"], trail, info
        break
    # fallback: search
    q = suggested
    d = api({"action": "query", "list": "search", "srsearch": q, "srnamespace": "14", "srlimit": "10"})
    hits = [h["title"] for h in d.get("query", {}).get("search", [])]
    d2 = None
    if hits:
        d2 = api({"action": "query", "titles": "|".join(hits), "prop": "categoryinfo"})
    best = None
    for p in (d2 or {}).get("query", {}).get("pages", []):
        t = p["title"]
        if tokens and not any(tok_match(x, tokens) for x in [t.replace(" ", "-")]) and \
                not any(tt.lower().replace("-", " ") in t.lower().replace("-", " ") for tt in tokens):
            if short.lower() not in t.lower():
                continue
        if re.search(r"\b(by|in|of|at|cockpit|model|crash)\b", t.split(":", 1)[1].replace(suggested, ""), re.I):
            continue
        sz = p.get("categoryinfo", {}).get("size", 0)
        if best is None or sz > best[1]:
            best = (t, sz)
    if best:
        info = cat_info(best[0])
        trail.append("search:" + best[0])
        return best[0], trail, info
    return None, trail, None


# ---------------------------------------------------------------- collection
def list_subcats(cat):
    out = []
    cont = {}
    for _ in range(3):
        p = {"action": "query", "list": "categorymembers", "cmtitle": cat, "cmtype": "subcat",
             "cmlimit": "500"}
        p.update(cont)
        d = api(p)
        out += [m["title"] for m in d.get("query", {}).get("categorymembers", [])]
        if "continue" in d:
            cont = {"cmcontinue": d["continue"]["cmcontinue"]}
        else:
            break
    return out


def list_files(cat, cont=None):
    p = {"action": "query", "generator": "categorymembers", "gcmtitle": cat, "gcmtype": "file",
         "gcmlimit": "50", "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata",
         "iiurlwidth": "500",
         "iiextmetadatafilter": "LicenseShortName|LicenseUrl|Artist|Credit|DateTimeOriginal"}
    if cont:
        p["gcmcontinue"] = cont
    d = api(p)
    pages = d.get("query", {}).get("pages", [])
    nxt = d.get("continue", {}).get("gcmcontinue")
    return pages, nxt


def accept_file(p, allow_wreck, tokens, reasons):
    t = p.get("title", "")
    ii = (p.get("imageinfo") or [{}])[0]
    if ii.get("mime") != "image/jpeg":
        reasons["mime"] = reasons.get("mime", 0) + 1
        return None
    w, h = ii.get("width", 0), ii.get("height", 0)
    if max(w, h) < 800:
        reasons["small"] = reasons.get("small", 0) + 1
        return None
    name = t[5:].rsplit(".", 1)[0].replace("_", " ")
    bm = BAD_FILE.search(name)
    if bm and not (allow_wreck and re.fullmatch(r"(?i)wreckage|wreck|crash|collision", bm.group(0))):
        reasons["title"] = reasons.get("title", 0) + 1
        return None
    if foreign_designation(name, tokens):
        reasons["foreign"] = reasons.get("foreign", 0) + 1
        return None
    em = ii.get("extmetadata", {})
    ls = em.get("LicenseShortName", {}).get("value", "")
    if not licence_ok(ls):
        reasons["licence"] = reasons.get("licence", 0) + 1
        return None
    if not ii.get("thumburl"):
        return None
    return {
        "title": t,
        "page": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(t.replace(" ", "_")),
        "author": strip_html(em.get("Artist", {}).get("value", "")),
        "license": strip_html(ls),
        "license_url": em.get("LicenseUrl", {}).get("value", ""),
        "credit": strip_html(em.get("Credit", {}).get("value", "")),
        "date": strip_html(em.get("DateTimeOriginal", {}).get("value", "")),
        "width": w, "height": h, "_thumb": ii["thumburl"],
    }


def collect_type(short, cat, tokens, allow_wreck):
    rng = random.Random(short)
    bad = BAD_CAT
    if allow_wreck:
        bad = re.compile(BAD_CAT.pattern.replace(r"crash(es)?|wreck(s|age)?|accidents?|incidents?|", "")
                         .replace("shot down|losses|destroyed|damaged|captured|trophies", "zzzz"), re.I)
    # BFS subcats
    discovered = {}  # title -> depth
    queue = [(cat, 0)]
    seen = {cat}
    calls = 0
    skipped = []
    while queue and calls < MAX_LIST_CALLS:
        # prefer meta ("by ...") categories, then shallow
        queue.sort(key=lambda x: (0 if re.search(r"\bby\b", x[0]) else 1, x[1]))
        c, dep = queue.pop(0)
        if dep >= 3:
            continue
        subs = list_subcats(c)
        calls += 1
        for s in subs:
            if s in seen:
                continue
            seen.add(s)
            nm = s.split(":", 1)[1]
            if bad.search(nm) or foreign_designation(nm, tokens) or not relevant(nm, short):
                skipped.append(s)
                continue
            discovered[s] = dep + 1
            queue.append((s, dep + 1))
    # choose file categories
    nonmeta = [c for c in discovered if not re.search(r"\bby\b", c)]
    rng.shuffle(nonmeta)
    nonmeta.sort(key=lambda c: discovered[c])
    shallow = nonmeta[:16]
    rest = nonmeta[16:]
    rng.shuffle(rest)
    file_cats = [cat] + shallow + rest[:MAX_FILE_CATS - 1 - len(shallow)]
    pools = {}
    conts = {}
    reasons = {}
    seen_titles = set()
    total_seen = 0

    def add(c, pages):
        nonlocal total_seen
        for p in pages:
            total_seen += 1
            if p["title"] in seen_titles:
                continue
            seen_titles.add(p["title"])
            r = accept_file(p, allow_wreck, tokens, reasons)
            if r:
                r["subcategory"] = c
                pools.setdefault(c, []).append(r)

    for c in file_cats:
        pages, nxt = list_files(c)
        add(c, pages)
        if nxt:
            conts[c] = nxt
    # extra pages if pool is thin
    extra = 0
    while sum(len(v) for v in pools.values()) < 70 and conts and extra < 10:
        c = max(conts, key=lambda k: (k == cat, len(pools.get(k, []))))
        pages, nxt = list_files(c, conts.pop(c))
        add(c, pages)
        if nxt:
            conts[c] = nxt
        extra += 1
    # round-robin selection, preferring new authors
    for v in pools.values():
        rng.shuffle(v)
    chosen, authors = [], set()
    order = list(pools.keys())
    rng.shuffle(order)
    for prefer_new in (True, False):
        progress = True
        while len(chosen) < TARGET and progress:
            progress = False
            for c in order:
                if len(chosen) >= TARGET:
                    break
                lst = pools[c]
                for i, r in enumerate(lst):
                    a = r["author"].lower()[:60]
                    if prefer_new and a in authors:
                        continue
                    chosen.append(lst.pop(i))
                    authors.add(a)
                    progress = True
                    break
    stats = {"list_calls": calls, "subcats_found": len(discovered), "subcats_skipped": len(skipped),
             "file_cats_queried": len(file_cats) + extra, "files_seen": total_seen,
             "accepted_pool": len(chosen) + sum(len(v) for v in pools.values()), "rejects": reasons}
    return chosen, stats


def load_manifest():
    if os.path.exists(MANIFEST):
        with open(MANIFEST) as f:
            return json.load(f)
    return {"retrieved": time.strftime("%Y-%m-%d"), "types": []}


def save_manifest(m):
    tmp = MANIFEST + ".tmp"
    with open(tmp, "w") as f:
        json.dump(m, f, indent=1, ensure_ascii=False)
    os.replace(tmp, MANIFEST)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "run"
    types = json.load(open(os.path.join(ROOT, "types.json")))
    overrides = json.load(open(OVERRIDES)) if os.path.exists(OVERRIDES) else {}
    resolved = json.load(open(RESOLVED)) if os.path.exists(RESOLVED) else {}
    for short, tc, sug in types:
        if short in resolved:
            continue
        tokens = TOKENS.get(short, [])
        if short in overrides:
            info = cat_info(overrides[short])
            resolved[short] = {"category": overrides[short], "trail": ["override"],
                               "files": info.get("files") if info else None,
                               "subcats": info.get("subcats") if info else None}
        else:
            cat, trail, info = resolve(short, sug, tokens)
            resolved[short] = {"category": cat, "trail": trail,
                               "files": (info or {}).get("files"), "subcats": (info or {}).get("subcats")}
        log("resolved", short, "->", resolved[short])
        json.dump(resolved, open(RESOLVED, "w"), indent=1)
    if mode == "resolve":
        return
    os.makedirs(PHOTOS, exist_ok=True)
    m = load_manifest()
    done = {t["short"] for t in m["types"]}
    for short, tc, sug in types:
        if short in done:
            continue
        cat = resolved[short]["category"]
        if not cat:
            log("NO CATEGORY for", short)
            continue
        tokens = TOKENS.get(short, [])
        allow_wreck = short in ("Shahed-136", "Bayraktar TB2", "Wing Loong II", "MQ-1", "MQ-9", "RQ-4")
        log("collecting", short, cat)
        chosen, stats = collect_type(short, cat, tokens, allow_wreck)
        slug = slugify(short)
        d = os.path.join(PHOTOS, slug)
        os.makedirs(d, exist_ok=True)
        files = []
        n = 0
        for r in chosen:
            n += 1
            fn = os.path.join(d, f"{n}.jpg")
            if not os.path.exists(fn) or os.path.getsize(fn) == 0:
                try:
                    data = http_get(r["_thumb"], "dl")
                except Exception as e:
                    log("download failed", r["title"], e)
                    n -= 1
                    continue
                with open(fn, "wb") as f:
                    f.write(data)
            rec = {"file": f"photos/{slug}/{n}.jpg"}
            rec.update({k: v for k, v in r.items() if not k.startswith("_")})
            files.append(rec)
        entry = {"short": short, "category": cat, "count": len(files), "stats": stats, "files": files}
        if allow_wreck:
            entry["note"] = "wreckage/crash and display photos allowed for this type"
        m["types"].append(entry)
        save_manifest(m)
        log("done", short, len(files), json.dumps(stats))


if __name__ == "__main__":
    main()
