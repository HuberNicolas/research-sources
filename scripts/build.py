#!/usr/bin/env python3
"""Build sources.csv and README.md from sources.xlsx.

sources.xlsx is the list as maintained in Excel. This script reads its first sheet
(cell values and the links behind the Website and Docs cells), writes sources.csv and
renders README.md. The overall rating is not read from the sheet: it is the mean of
Bedienbarkeit, Umfang, Qualität and Ansehen, rounded to one decimal, as in the sheet.

Usage:
  python3 scripts/build.py                 # sources.xlsx -> sources.csv, README.md
  python3 scripts/build.py --xlsx FILE     # read another spreadsheet instead

Only the standard library is used (the .xlsx file is read as zipped XML).
"""

import argparse
import csv
import re
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / "sources.xlsx"
CSV = ROOT / "sources.csv"
README = ROOT / "README.md"

FIELDS = [
    "Quelle",
    "Bereich",
    "Website",
    "Website-URL",
    "API (Beispiel-Aufruf)",
    "Docs",
    "Docs-URL",
    "API-Key",
    "Hinweis",
    "Bedienbarkeit",
    "Umfang",
    "Qualität",
    "Ansehen",
    "Python",
    "Python-Weg",
    "Favorit",
]
RATINGS = ["Bedienbarkeit", "Umfang", "Qualität", "Ansehen"]

INTRO = """<div align="center">

# Research Sources

**Where to find scientific literature, data and reference knowledge, and how to query it by API or from Python**

![Sources](https://img.shields.io/badge/Sources-<!-- n -->-0A66C2)
![Excel](https://img.shields.io/badge/Excel-source-217346?logo=microsoftexcel&logoColor=white)
![CSV](https://img.shields.io/badge/CSV-export-555555)
![Python](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-none-brightgreen)
![Ruff](https://img.shields.io/badge/Ruff-D7FF64?logo=ruff&logoColor=black)
![License](https://img.shields.io/badge/License-MIT-yellow)

[Areas](#areas) · [Legend](#legend) · [Update](#update) · [Data](#data)

</div>

A curated list of databases, search engines, preprint servers, journals, societies and tools, grouped by area, with a
rating, the API access and the easiest way to use each one from Python. The list is maintained in Excel; this page is
generated from it.

## Features

- 📚 **<!-- stats -->**
- ⭐ **Favourites first**, then sorted by rating within each area
- 🔌 **API access at a glance**: free, key, subscription or none, linked to the API documentation
- 🐍 **Python route** for each source (library or plain HTTP), with example API calls
- 📄 **Excel and CSV**: [`sources.xlsx`](sources.xlsx) to edit, [`sources.csv`](sources.csv) to read with code
- 📦 **No dependencies**: the build script uses only the Python standard library

> [!NOTE]
> Compiled in December 2026 for my own research, with a focus on Zurich (UZH, ZB, ETH). The area names and notes in the
> list are in German. Availability and API terms change; check the linked documentation before you rely on a source.

## Legend

| Column | Meaning |
|---|---|
| ⭐ | Favourite |
| Rating | Mean of usability, coverage, quality and reputation, each 1–5 |
| API | *free* (no key), *key* (free key), *subscription*, *on request* or *none*; the link opens the API documentation |
| Python | How well the source works from Python (1–5), and how |
| Note | Short note from the list (German) |

`KEY` and `DEINE@MAIL` in the example calls are placeholders for your API key and e-mail address.
"""

API_LABEL = {
    "Nein": "free",
    "Ja (gratis)": "key",
    "Ja (Abo)": "subscription",
    "Auf Anfrage": "on request",
    "Keine API": "none",
}


# ---------- import from .xlsx ----------

NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}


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
    links = {h.get("ref"): rels.get(h.get(f"{{{NS['r']}}}id")) for h in sheet.iter(f"{{{NS['m']}}}hyperlink")}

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

        def get(name):
            return cells.get(by_name.get(name), ("", None))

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
    stats = f"{len(rows)} sources in {len(groups)} areas**, {favs} of them favourites and {apis} with an API"
    lines = [INTRO.replace("<!-- stats -->**", stats).replace("<!-- n -->", str(len(rows))), "## Areas", ""]
    lines += [f"- [{b}](#{anchor(b)}) ({len(rs)})" for b, rs in groups.items()]
    for b, rs in groups.items():
        rs.sort(key=lambda r: (not r["Favorit"], -float(r["Ø"] or 0), r["Quelle"].lower()))
        lines += ["", f"## {b}", "", "| | Source | Rating | API | Python | Note |", "|---|---|---|---|---|---|"]
        for r in rs:
            api = API_LABEL.get(r["API-Key"], r["API-Key"])
            api = link(api, r["Docs-URL"]) if r["API-Key"] != "Keine API" else api
            py = " · ".join(
                x for x in [r["Python"], cell(r["Python-Weg"]) if r["Python-Weg"] not in ("", "–") else ""] if x
            )
            lines.append(
                f"| {'⭐' if r['Favorit'] else ''} | {link(r['Quelle'], r['Website-URL'])} | {r['Ø']} "
                f"| {api} | {py} | {cell(r['Hinweis'])} |"
            )
        calls = [r for r in rs if is_call(r["API (Beispiel-Aufruf)"])]
        if calls:
            lines += ["", "<details><summary>Example API calls</summary>", ""]
            lines += [f"- **{r['Quelle']}**: `{r['API (Beispiel-Aufruf)']}`" for r in calls]
            lines += ["", "</details>"]
    lines += ["", OUTRO.strip()]
    README.write_text("\n".join(lines) + "\n")


OUTRO = """
## Update

Edit [`sources.xlsx`](sources.xlsx) in Excel or Numbers, then rebuild `sources.csv` and this page:

```bash
python3 scripts/build.py
```

To read a spreadsheet from somewhere else, pass `--xlsx PATH`.

Lint and format the script with [Ruff](https://docs.astral.sh/ruff/):

```bash
uvx ruff check --fix .
```

```bash
uvx ruff format .
```

## Data

[`sources.csv`](sources.csv) has one row per source, with the column names of the spreadsheet: `Quelle` (source),
`Bereich` (area), `Website` and `Website-URL`, `API (Beispiel-Aufruf)` (example call), `Docs` and `Docs-URL`,
`API-Key` (`Nein`, `Ja (gratis)`, `Ja (Abo)`, `Auf Anfrage`, `Keine API`), `Hinweis` (note), the ratings
`Bedienbarkeit`, `Umfang`, `Qualität`, `Ansehen` and `Python` (1–5), `Python-Weg` (Python route) and `Favorit`.

## License

The list and the code are licensed under the [MIT License](LICENSE). The names and websites of the listed services
belong to their owners.

## Author

Nicolas Huber · [GitHub](https://github.com/HuberNicolas) · nicolas.huber.dev@gmail.com
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--xlsx", default=str(XLSX), help="spreadsheet to read (default: sources.xlsx)")
    args = ap.parse_args()
    rows = read_xlsx(Path(args.xlsx).expanduser())
    with CSV.open("w", newline="") as f:
        w = csv.DictWriter(f, FIELDS)
        w.writeheader()
        w.writerows(rows)
    render(rows)
    print(f"wrote {CSV.name} and {README.name} ({len(rows)} sources)")


if __name__ == "__main__":
    main()
