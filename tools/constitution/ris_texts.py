"""Writes texts with constitutional rank that RIS consolidates as separate norms (the Treaty of Saint-Germain,
Part III Section V, made constitutional law by Art. 149(1) B-VG; the European Convention on Human Rights and its
Protocols, given constitutional rank by BVG BGBl. Nr. 59/1964; and the Anlage to the B-VG, which Art. 151(51) Z 8 refers to) into bundesverfassungsgesetze/<year>/<name>/.

    python -X utf8 tools/constitution/ris_texts.py --repo DIR --cache DIR [--fetch]

--fetch reads each norm from the RIS OGD API v2.6 (Bundesrecht, Applikation BrKons, Fassung vom = today), one
request at a time two seconds apart, only from 20:00 to 05:00 Vienna time or at weekends (the RIS OGD terms this
repository follows); without it the saved documents in --cache are used. For each document the "Text" block of its
HTML is turned into Markdown: headings (h2/h3) as "### ...", paragraphs one per block; the screen-reader duplicates
(class "sr-only") are dropped. One file per Artikel (art-NNN.md), Anlage (anlage-N.md) or other part; where RIS also files a
provision of an amending instrument under the same number, that file gets the instrument as suffix. Every line
written is checked to occur in the document's visible text ("N/N match"). Standard library only.
"""
import argparse, datetime, html, json, os, re, sys, time, urllib.parse, urllib.request, zoneinfo

API = "https://data.bka.gv.at/ris/api/v2.6/Bundesrecht"
NORMS = [  # Gesetzesnummer, folder, articles to keep (None = all)
    ("10000044", "bundesverfassungsgesetze/1920/staatsvertrag-von-st-germain-art-62-69", ["Art. %d" % i for i in range(62, 70)]),
    ("10000308", "bundesverfassungsgesetze/1958/emrk", None),
    ("10000138", "bundesverfassungsgesetze/1930/b-vg", ["Anl. 1"]),  # the Anlage to Art. 151(51) Z 8
    ("10000309", "bundesverfassungsgesetze/1958/emrk-zusatzprotokoll", None),
    ("10000465", "bundesverfassungsgesetze/1969/emrk-protokoll-nr-4", None),
    ("10000793", "bundesverfassungsgesetze/1985/emrk-protokoll-nr-6", None),
    ("10000970", "bundesverfassungsgesetze/1988/emrk-protokoll-nr-7", None),
    ("20003941", "bundesverfassungsgesetze/2005/emrk-protokoll-nr-13", None),
]


def get(url, last=[0.0]):
    now = datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Vienna"))
    if not (now.weekday() >= 5 or now.hour >= 20 or now.hour < 5):
        raise SystemExit("outside RIS OGD hours")
    time.sleep(max(0, 2 - (time.time() - last[0])))
    last[0] = time.time()
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "lexifina-constitution"}),
                                  timeout=120).read()


def fetch(gnr, d):
    os.makedirs(d, exist_ok=True)
    docs, page = [], 1
    while True:
        q = {"Applikation": "BrKons", "Gesetzesnummer": gnr, "DokumenteProSeite": "OneHundred", "Seitennummer": page,
             "Fassung.FassungVom": datetime.date.today().isoformat()}
        r = json.loads(get(API + "?" + urllib.parse.urlencode(q)))["OgdSearchResult"]["OgdDocumentResults"]
        got = r.get("OgdDocumentReference") or []
        got = got if isinstance(got, list) else [got]
        docs += got
        if len(docs) >= int(r["Hits"]["#text"]) or not got:
            break
        page += 1
    for i, doc in enumerate(docs, 1):
        json.dump(doc, open(os.path.join(d, "%03d.json" % i), "w", encoding="utf-8"), ensure_ascii=False)
        crs = doc["Data"]["Dokumentliste"]["ContentReference"]
        for cr in (crs if isinstance(crs, list) else [crs]):
            us = cr["Urls"]["ContentUrl"]
            h = [u["Url"] for u in (us if isinstance(us, list) else [us]) if u["DataType"] == "Html"]
            if h:
                open(os.path.join(d, "%03d.html" % i), "wb").write(get(h[0]))
                break


def blocks(page):
    b = re.sub(r'<span class="sr-only">.*?</span>', "", page, flags=re.S)
    m = re.search(r'<h1 class="Titel[^"]*">Text</h1>(.*?)(?=<div class="contentBlock"><h1|</body>)', b, re.S)
    if not m:
        return []
    out = []
    for tag, inner in re.findall(r"<(h2|h3|h4|p|li|td)\b[^>]*>(.*?)</\1>", m.group(1), re.S):
        t = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<br\s*/?>", " ", inner)))
        t = re.sub(r"\s+", " ", t).strip()
        if t:
            out.append(("### " if tag in ("h2", "h3", "h4") else "") + t)
    return out


def fname(apa):
    m = re.match(r"Art\.\s*(\d+)([a-z]?)", apa)
    if m:
        return "art-%03d%s.md" % (int(m.group(1)), m.group(2))
    m = re.match(r"Anl\.\s*(\S+)", apa)
    if m:
        return "anlage-%s.md" % m.group(1)
    return re.sub(r"[^a-z0-9]+", "-", apa.lower()).strip("-") + ".md"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--cache", required=True)
    ap.add_argument("--fetch", action="store_true")
    a = ap.parse_args()
    if a.fetch:
        for gnr, _, _ in NORMS:
            fetch(gnr, os.path.join(a.cache, gnr))
    total = ok = 0
    for gnr, folder, keep in NORMS:
        d = os.path.join(a.cache, gnr)
        docs = sorted(f for f in os.listdir(d) if f.endswith(".json"))
        out = os.path.join(a.repo, folder)
        os.makedirs(out, exist_ok=True)
        dates, n, seen = [], 0, set()
        for f in docs:
            meta = json.load(open(os.path.join(d, f), encoding="utf-8"))["Data"]["Metadaten"]["Bundesrecht"]
            br = meta["BrKons"]
            apa = br.get("ArtikelParagraphAnlage") or ""
            if br.get("Dokumenttyp") == "Norm" or (keep and apa not in keep):
                continue
            hp = os.path.join(d, f[:-5] + ".html")
            page = open(hp, encoding="utf-8").read()
            lines = blocks(page)
            if not lines:
                continue
            vis = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r'<span class="sr-only">.*?</span>', "", page, flags=re.S))))
            for l in lines:
                total += 1
                ok += l.lstrip("# ").strip() in vis
            name = fname(apa)
            if name in seen:  # a provision of an amending instrument that RIS files under the same number
                name = name[:-3] + "-" + re.sub(r"[^a-z0-9]+", "-", (br.get("Kundmachungsorgan") or "").lower()).strip("-") + ".md"
            seen.add(name)
            with open(os.path.join(out, name), "w", encoding="utf-8", newline="\n") as fh:
                fh.write("\n\n".join(lines) + "\n")
            dates.append(br.get("Inkrafttretensdatum") or "")
            n += 1
        print("%s %s: %d files, latest in force %s" % (gnr, folder, n, max(dates) if dates else "-"))
    print("%d/%d match" % (ok, total))
    if ok != total:
        raise SystemExit("mismatch")


if __name__ == "__main__":
    main()
