#!/usr/bin/env python3
"""Build README.md from sources.csv.

sources.csv is the data: one row per source (database, search engine, journal, tool).
The overall rating (Ø) is not stored; it is the mean of the four ratings
Bedienbarkeit, Umfang, Qualität and Ansehen, rounded to one decimal.

Usage:
  python3 scripts/build.py                      # sources.csv -> README.md
  python3 scripts/build.py --import FILE.xlsx   # FILE.xlsx -> sources.csv, then README.md

Only the standard library is used (the .xlsx file is read as zipped XML).
"""
import argparse
import csv
import re
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "sources.csv"
README = ROOT / "README.md"

FIELDS = ["Quelle", "Bereich", "Website", "Website-URL", "API (Beispiel-Aufruf)", "Docs", "Docs-URL",
          "API-Key", "Hinweis", "Bedienbarkeit", "Umfang", "Qualität", "Ansehen", "Python",
          "Python-Weg", "Favorit"]
RATINGS = ["Bedienbarkeit", "Umfang", "Qualität", "Ansehen"]

INTRO = """# Wissenschaftliche Quellen

Wo man wissenschaftliche Literatur, Daten und Fachwissen findet, und wie man sie per API oder Python abfragt: Datenbanken, Suchmaschinen, Preprint-Server, Journals, Fachgesellschaften und Werkzeuge.

<!-- stats -->

## Legende

- ⭐ Favorit
- **Ø**: Mittel aus Bedienbarkeit, Umfang, Qualität und Ansehen (je 1–5)
- **API**: *frei* (ohne Key), *Key* (gratis), *Abo* (kostenpflichtig), *auf Anfrage* oder *keine*. Der Link führt zur API-Dokumentation.
- **Python**: Wie gut sich die Quelle aus Python nutzen lässt (1–5), und womit
- Beispiel-Aufrufe der APIs stehen jeweils unter der Tabelle. `KEY` und `DEINE@MAIL` sind Platzhalter.

Die Daten stehen in [`sources.csv`](sources.csv). Diese Seite wird mit `python3 scripts/build.py` daraus erzeugt.
"""

API_LABEL = {"Nein": "frei", "Ja (gratis)": "Key", "Ja (Abo)": "Abo", "Auf Anfrage": "auf Anfrage",
             "Keine API": "keine"}


# ---------- import from .xlsx ----------

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
      "rel": "http://schemas.openxmlformats.org/package/2006/relationships"}


def col_index(ref):
    n = 0
    for ch in re.match(r"[A-Z]+", ref).group():
        n = n * 26 + ord(ch) - 64
    return n - 1


def read_xlsx(path):
    """Return the rows of the first sheet as dicts, plus the hyperlink targets of the
    Website and Docs cells."""
    z = zipfile.ZipFile(path)
    strings = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
            strings.append("".join(t.text or "" for t in si.iter(f"{{{NS['m']}}}t")))
    sheet = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
    rels = {}
    if "xl/worksheets/_rels/sheet1.xml.rels" in z.namelist():
        for r in ET.fromstring(z.read("xl/worksheets/_rels/sheet1.xml.rels")).findall("rel:Relationship", NS):
            rels[r.get("Id")] = r.get("Target")
    links = {h.get("ref"): rels.get(h.get(f"{{{NS['r']}}}id"))
             for h in sheet.iter(f"{{{NS['m']}}}hyperlink")}

    grid = []
    for row in sheet.iter(f"{{{NS['m']}}}row"):
        cells = {}
        for c in row.findall("m:c", NS):
            v, t = c.find("m:v", NS), c.get("t")
            if t == "s" and v is not None:
                val = strings[int(v.text)]
            elif t == "inlineStr":
                val = "".join(x.text or "" for x in c.iter(f"{{{NS['m']}}}t"))
            else:
                val = v.text if v is not None else ""
            cells[col_index(c.get("r"))] = (val.strip(), links.get(c.get("r")))
        grid.append((row.get("r"), cells))

    header = {i: v for i, (v, _) in grid[0][1].items()}
    by_name = {name: i for i, name in header.items()}
    out = []
    for _, cells in grid[1:]:
        get = lambda name: cells.get(by_name.get(name), ("", None))
        if not get("Quelle")[0]:
            continue
        rec = {f: get(f)[0] for f in FIELDS if f in by_name}
        rec["Website-URL"] = get("Website")[1] or ""
        rec["Docs-URL"] = get("Docs")[1] or ""
        for f in RATINGS + ["Python"]:
            if rec.get(f):
                rec[f] = str(int(float(rec[f])))
        out.append({f: rec.get(f, "") for f in FIELDS})
    return out


# ---------- render ----------

def overall(rec):
    vals = [int(rec[f]) for f in RATINGS if rec[f]]
    if not vals:
        return ""
    return str(Decimal(sum(vals) / len(vals)).quantize(Decimal("0.1"), ROUND_HALF_UP))


def cell(s):
    return s.replace("|", "\\|").replace("\n", " ")


def link(text, url):
    return f"[{cell(text)}]({url})" if url else cell(text)


def anchor(s):
    s = s.lower().replace(" ", "-")
    return re.sub(r"[^\w\-äöü]", "", s)


def is_call(s):
    return bool(re.match(r"(https?://|POST |GET |Python:|CLI:|R:|CSV:|GraphQL:|OAI-PMH:)", s))


def render(rows):
    groups = defaultdict(list)
    for r in rows:  # keep the order in which the areas first appear
        groups[r["Bereich"]].append(r)
    for r in rows:
        r["Ø"] = overall(r)
    favs = sum(1 for r in rows if r["Favorit"])
    apis = sum(1 for r in rows if r["API-Key"] != "Keine API")
    lines = [INTRO.replace("<!-- stats -->",
             f"{len(rows)} Quellen in {len(groups)} Bereichen, davon {favs} Favoriten und {apis} mit API."),
             "## Bereiche", ""]
    lines += [f"- [{b}](#{anchor(b)}) ({len(rs)})" for b, rs in groups.items()]
    for b, rs in groups.items():
        rs.sort(key=lambda r: (not r["Favorit"], -float(r["Ø"] or 0), r["Quelle"].lower()))
        lines += ["", f"## {b}", "", "| | Quelle | Ø | API | Python | Hinweis |", "|---|---|---|---|---|---|"]
        for r in rs:
            api = API_LABEL.get(r["API-Key"], r["API-Key"])
            api = link(api, r["Docs-URL"]) if r["API-Key"] != "Keine API" else api
            py = " · ".join(x for x in [r["Python"], cell(r['Python-Weg']) if r["Python-Weg"] not in ("", "–") else ""] if x)
            lines.append(f"| {'⭐' if r['Favorit'] else ''} | {link(r['Quelle'], r['Website-URL'])} | {r['Ø']} "
                         f"| {api} | {py} | {cell(r['Hinweis'])} |")
        calls = [r for r in rs if is_call(r["API (Beispiel-Aufruf)"])]
        if calls:
            lines += ["", "<details><summary>API-Beispiele</summary>", ""]
            lines += [f"- **{r['Quelle']}**: `{r['API (Beispiel-Aufruf)']}`" for r in calls]
            lines += ["", "</details>"]
    README.write_text("\n".join(lines) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--import", dest="xlsx", help="read this .xlsx file into sources.csv first")
    args = ap.parse_args()
    if args.xlsx:
        rows = read_xlsx(Path(args.xlsx).expanduser())
        with CSV.open("w", newline="") as f:
            w = csv.DictWriter(f, FIELDS)
            w.writeheader()
            w.writerows(rows)
        print(f"imported {len(rows)} sources into {CSV.name}")
    with CSV.open(newline="") as f:
        rows = list(csv.DictReader(f))
    render(rows)
    print(f"wrote {README.name} ({len(rows)} sources)")


if __name__ == "__main__":
    main()
