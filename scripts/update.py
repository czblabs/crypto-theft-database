#!/usr/bin/env python3
"""Fetch the current case list and the iPhone page's data from czb.com and rebuild data/ and the tables in the two READMEs.

Standard library only. Usage: python3 scripts/update.py [--from-file cases.csv [iphone.json]]
Stops without writing anything when the download looks wrong (see check()).
"""
import collections
import csv
import io
import json
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = "https://czb.com/hacks.php?format=csv"
# The page https://czb.com/en/hacks/iphone.html as data: flaws and attack kits behind iPhone wallet thefts, not cases.
IPHONE_SOURCE = "https://czb.com/hacks.php?format=iphone"
IPHONE_FIELDS = ["key", "name", "public", "needs", "fixed", "versions", "way_in", "takes", "fix", "stolen", "what_to_do", "case", "page", "sources"]
FIELDS = ["date", "name", "who", "how", "chains", "assets", "loss_usd", "recovered_usd", "attribution", "page", "sources"]
WHO = {"exchange", "bridge", "defi", "wallet", "individual", "service", "chain"}
HOW = {"key", "signing", "contract", "oracle", "governance", "supply_chain", "phishing", "weak_key", "insider", "unknown"}


def load(text):
    reader = csv.DictReader(io.StringIO(text.lstrip("﻿")))
    if reader.fieldnames != FIELDS:
        raise SystemExit(f"unexpected columns: {reader.fieldnames}")
    rows = []
    for raw in reader:
        # The download puts ' before a cell that a spreadsheet would read as a formula.
        cell = {k: re.sub(r"^'(?=[=+\-@])", "", v or "").strip() for k, v in raw.items()}
        rows.append({
            "date": cell["date"],
            "name": cell["name"],
            "who": cell["who"],
            "how": cell["how"],
            "chains": [c.strip() for c in cell["chains"].split(";") if c.strip()],
            "assets": cell["assets"] or None,
            "loss_usd": int(cell["loss_usd"]) if cell["loss_usd"] else None,
            "recovered_usd": int(cell["recovered_usd"]) if cell["recovered_usd"] else None,
            "attribution": cell["attribution"] or None,
            "page": cell["page"],
            "sources": cell["sources"].split(),
        })
    return sorted(rows, key=lambda r: (r["date"], r["name"]), reverse=True)


def check(rows, before):
    bad = []
    for r in rows:
        who = f"{r['date']} {r['name']}"
        if not re.fullmatch(r"20\d\d-\d\d(-\d\d)?", r["date"]):
            bad.append(f"{who}: date")
        if not r["name"] or r["who"] not in WHO or r["how"] not in HOW:
            bad.append(f"{who}: name, who or how")
        if not r["chains"] or len(r["sources"]) < 2 or not all(s.startswith("https://") for s in r["sources"]):
            bad.append(f"{who}: chains or sources")
        if not re.fullmatch(r"https://czb\.com/en/hacks/[a-z0-9-]+\.html", r["page"]):
            bad.append(f"{who}: page")
        if r["loss_usd"] is not None and r["recovered_usd"] is not None and r["recovered_usd"] > r["loss_usd"]:
            bad.append(f"{who}: more recovered than lost")
    if len({r["page"] for r in rows}) != len(rows):
        bad.append("the same page twice")
    if len(rows) < 0.95 * before:
        bad.append(f"only {len(rows)} cases, there were {before}")
    return bad


def check_iphone(data):
    """Every part is there, dates and codes are known, every entry has https sources."""
    parts = ("latest_ios", "codes", "flaws", "by_ios", "findings", "wallets_named", "claims")
    bad = [f"iphone: no {part}" for part in parts if not data.get(part)]
    if bad:
        return bad
    day = re.compile(r"20\d\d-\d\d-\d\d")
    if not day.fullmatch(str(data.get("checked", ""))):
        bad.append("iphone: checked")
    for f in data["flaws"]:
        if list(f) != IPHONE_FIELDS:
            bad.append(f"iphone {f.get('key')}: fields")
        elif not day.fullmatch(f["public"]) or f["needs"] not in data["codes"]["needs"] or f["fixed"] not in data["codes"]["fixed"]:
            bad.append(f"iphone {f['key']}: date or codes")
    for r in data["flaws"] + data["findings"] + data["claims"] + [data["wallets_named"]]:
        if not r.get("sources") or not all(s.startswith("https://") for s in r["sources"]):
            bad.append(f"iphone {r.get('key', 'wallets')}: sources")
    return bad


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "crypto-theft-database-update"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read().decode("utf-8")


def money(usd):
    if not usd:
        return "–"
    if usd >= 1e9:
        return f"${usd / 1e9:.2f}B"
    return f"${usd / 1e6:,.1f}M" if usd >= 1e6 else f"${usd / 1e3:,.0f}K"


def yearly(rows, zh=False):
    years = collections.defaultdict(list)
    for r in rows:
        years[r["date"][:4]].append(r)
    out = ["| 年份 | 起数 | 损失 | 已归还 | 最大的一起 |" if zh else "| Year | Cases | Lost | Returned | Largest case |", "|---|---:|---:|---:|---|"]
    for year in sorted(years, reverse=True):
        group = years[year]
        top = max(group, key=lambda r: r["loss_usd"] or 0)
        back = sum(r["recovered_usd"] or 0 for r in group)
        page = top["page"].replace("/en/", "/") if zh else top["page"]
        out.append(f"| {year} | {len(group)} | {money(sum(r['loss_usd'] or 0 for r in group))} | {money(back)} | [{top['name']}]({page}) {money(top['loss_usd'])} |")
    lost, back = sum(r["loss_usd"] or 0 for r in rows), sum(r["recovered_usd"] or 0 for r in rows)
    out.append(f"| **{'合计' if zh else 'All'}** | **{len(rows)}** | **{money(lost)}** | **{money(back)}** | |")
    return "\n".join(out)


def put_table(path, table):
    text = path.read_text(encoding="utf-8")
    new, n = re.subn(r"(<!-- table -->\n).*?(\n<!-- /table -->)", lambda m: m[1] + table + m[2], text, flags=re.S)
    if n != 1:
        raise SystemExit(f"{path.name}: no table markers")
    path.write_text(new, encoding="utf-8")


def main():
    if sys.argv[1:2] == ["--from-file"]:
        text = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8")
        iphone_text = pathlib.Path(sys.argv[3]).read_text(encoding="utf-8") if len(sys.argv) > 3 else fetch(IPHONE_SOURCE)
    else:
        text, iphone_text = fetch(SOURCE), fetch(IPHONE_SOURCE)
    rows = load(text)
    iphone = json.loads(iphone_text)
    target = ROOT / "data" / "incidents.json"
    before = len(json.loads(target.read_text(encoding="utf-8"))) if target.exists() else 0
    bad = check(rows, before) + check_iphone(iphone)
    if bad:
        raise SystemExit("nothing written:\n  " + "\n  ".join(bad))
    target.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    with open(ROOT / "data" / "incidents.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(FIELDS)
        for r in rows:
            cells = ["; ".join(r[k]) if k == "chains" else " ".join(r[k]) if k == "sources" else "" if r[k] is None else r[k] for k in FIELDS]
            writer.writerow(["'" + c if isinstance(c, str) and c[:1] in "=+-@" and c else c for c in cells])
    (ROOT / "data" / "iphone-flaws.json").write_text(json.dumps(iphone, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    with open(ROOT / "data" / "iphone-flaws.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(IPHONE_FIELDS)
        for r in iphone["flaws"]:
            cells = [" ".join(r[k]) if k == "sources" else "" if r[k] is None else r[k] for k in IPHONE_FIELDS]
            writer.writerow(["'" + c if isinstance(c, str) and c[:1] in "=+-@" and c else c for c in cells])
    put_table(ROOT / "README.md", yearly(rows))
    put_table(ROOT / "README.zh-CN.md", yearly(rows, zh=True))
    print(f"{len(rows)} cases, {money(sum(r['loss_usd'] or 0 for r in rows))}; {len(iphone['flaws'])} iPhone flaws")


if __name__ == "__main__":
    main()
