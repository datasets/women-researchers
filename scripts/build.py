"""Build women's share of researchers by country from the UNESCO Institute for Statistics (UIS) API.

Indicator FRESP.THC: female researchers as a percentage of total researchers (headcount).
Writes:
  data/countries.csv  one row per country and year
  data/latest.csv     each country's latest year
  data/regions.csv    world and SDG regions (UIS publishes them for 2013 and 2023)

Standard library only. Run: python3 scripts/build.py
"""
import csv
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
API = "https://api.uis.unesco.org/api/public/"


def get(path, tries=4):
    for i in range(1, tries + 1):
        try:
            req = urllib.request.Request(API + path, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read())
        except Exception:
            if i == tries:
                raise
            time.sleep(30 * i)


def main():
    recs = get("data/indicators?indicator=FRESP.THC")["records"]
    geo = {g["id"]: g["name"] for g in get("definitions/geounits")}
    nat = [r for r in recs if len(r["geoUnit"]) == 3 and r["value"] is not None]
    reg = [r for r in recs if r["geoUnit"].startswith("SDG: ") and r["value"] is not None]
    if len(nat) < 1500 or not any(r["geoUnit"] == "SDG: World" for r in reg):
        sys.exit(f"unexpected response: {len(nat)} national rows")
    qual = {None: "", "NAT_EST": "national estimate", "UIS_EST": "UIS estimate"}
    rows = sorted([[geo.get(r["geoUnit"], r["geoUnit"]), r["geoUnit"], r["year"], f"{r['value']:.1f}", qual.get(r["qualifier"], r["qualifier"] or "")] for r in nat],
                  key=lambda x: (x[0], x[2]))
    latest = {}
    for x in rows:
        latest[x[1]] = x
    regions = sorted([[r["geoUnit"][5:], r["year"], f"{r['value']:.1f}"] for r in reg], key=lambda x: (x[0] != "World", x[0], x[1]))
    for name, head, data in [
        ("countries.csv", ["country", "iso3", "year", "women_researchers_pct", "estimate"], rows),
        ("latest.csv", ["country", "iso3", "year", "women_researchers_pct", "estimate"], sorted(latest.values(), key=lambda x: -float(x[3]))),
        ("regions.csv", ["region", "year", "women_researchers_pct"], regions),
    ]:
        with open(ROOT / "data" / name, "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(head)
            w.writerows(data)
    print(f"{len(rows)} country-years, {len(latest)} countries, {len(regions)} region-years")


if __name__ == "__main__":
    main()
