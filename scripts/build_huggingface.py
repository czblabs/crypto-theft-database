#!/usr/bin/env python3
"""Build the folder that goes to Hugging Face: the data files and the dataset card with current numbers.

Standard library only. Usage: python3 scripts/build_huggingface.py OUTPUT_FOLDER
Prints changed=true or changed=false. It is false when Hugging Face already has the same data and card text.
"""
import calendar
import datetime
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIVE = "https://huggingface.co/datasets/czbweb3/crypto-theft-database/resolve/main/"
DATE = r"(Last change: )\d{4}-\d\d-\d\d"


def live(name):
    try:
        with urllib.request.urlopen(LIVE + name, timeout=60) as response:
            return response.read()
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return b""
        raise


def card(rows, today):
    last = max(r["date"] for r in rows)
    values = {
        "N": str(len(rows)),
        "MONTH": f"{calendar.month_name[int(last[5:7])]} {last[:4]}",
        "LOST": f"{sum(r['loss_usd'] or 0 for r in rows) / 1e9:.2f}",
        "BACK": f"{sum(r['recovered_usd'] or 0 for r in rows) / 1e9:.2f}",
        "DATE": today,
    }
    text = (ROOT / "huggingface" / "README.template.md").read_text(encoding="utf-8")
    for key, value in values.items():
        text = text.replace(f"@@{key}@@", value)
    if "@@" in text:
        raise SystemExit("the card still has an empty place")
    return text


def main():
    out = pathlib.Path(sys.argv[1])
    (out / "data").mkdir(parents=True, exist_ok=True)
    files = {f"data/{name}": (ROOT / "data" / name).read_bytes() for name in ("incidents.csv", "incidents.json", "iphone-flaws.csv", "iphone-flaws.json")}
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    files["README.md"] = card(json.loads(files["data/incidents.json"]), today).encode("utf-8")
    for name, content in files.items():
        (out / name).write_bytes(content)
    plain = lambda content: re.sub(DATE, r"\1", content.decode("utf-8"))
    changed = any(plain(content) != plain(live(name)) for name, content in files.items())
    print(f"changed={'true' if changed else 'false'}")


if __name__ == "__main__":
    main()
