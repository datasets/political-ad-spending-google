"""Build the political ad spending tables from Google's Political Ads Transparency bundle.

Usage: python3 scripts/build.py <google-political-ads-advertiser-weekly-spend.csv>

Sums advertisers' weekly spend by country (each country's spend is reported in
its own currency) from January 2020: Google keeps seven years of data, so
weeks before about December 2019 are incomplete.
"""
import csv
import sys
from collections import defaultdict

START = "2020-01-01"
# currency column -> (ISO 3166-1 alpha-2, country)
REGIONS = {
    "USD": ("US", "United States"), "INR": ("IN", "India"), "GBP": ("GB", "United Kingdom"),
    "NZD": ("NZ", "New Zealand"), "ILS": ("IL", "Israel"), "AUD": ("AU", "Australia"),
    "TWD": ("TW", "Taiwan"), "BRL": ("BR", "Brazil"), "ARS": ("AR", "Argentina"),
    "ZAR": ("ZA", "South Africa"), "CLP": ("CL", "Chile"), "MXN": ("MX", "Mexico"),
}

week = defaultdict(float)
week_n = defaultdict(int)
month = defaultdict(float)
adv = defaultdict(float)
adv_name = {}
for r in csv.DictReader(open(sys.argv[1], newline="")):
    w = r["Week_Start_Date"]
    if w < START:
        continue
    for cur in REGIONS:
        v = float(r.get("Spend_" + cur) or 0)
        if v > 0:
            week[(cur, w)] += v
            week_n[(cur, w)] += 1
            month[(cur, w[:7])] += v
            adv[(cur, r["Advertiser_ID"])] += v
            adv_name[r["Advertiser_ID"]] = r["Advertiser_Name"].strip()

weekly = [{"week_start": w, "country_code": REGIONS[c][0], "country": REGIONS[c][1], "currency": c,
           "spend": f"{v:.0f}", "advertisers": week_n[(c, w)]} for (c, w), v in sorted(week.items(), key=lambda kv: (kv[0][0] != "USD", kv[0]))]
monthly = [{"month": m + "-01", "country_code": REGIONS[c][0], "country": REGIONS[c][1], "currency": c,
            "spend": f"{v:.0f}", "spend_millions": f"{v / 1e6:.2f}"} for (c, m), v in sorted(month.items(), key=lambda kv: (kv[0][0] != "USD", kv[0]))]
top = []
for c in REGIONS:
    ranked = sorted(((v, a) for (cc, a), v in adv.items() if cc == c), reverse=True)
    total = sum(v for v, _ in ranked)
    for i, (v, a) in enumerate(ranked[:25], 1):
        top.append({"country_code": REGIONS[c][0], "country": REGIONS[c][1], "currency": c, "rank": i,
                    "advertiser_id": a, "advertiser": adv_name[a], "spend": f"{v:.0f}",
                    "share_of_country_pct": f"{100 * v / total:.1f}"})

# Checks: the build stops if any fails.
assert len({(r["country_code"], r["week_start"]) for r in weekly}) == len(weekly)
us = sum(float(r["spend"]) for r in weekly if r["currency"] == "USD")
assert 2e9 < us < 6e9, us
assert abs(us - sum(float(r["spend"]) for r in monthly if r["currency"] == "USD")) < 1

for name, rows in (("weekly-spend", weekly), ("monthly-spend", monthly), ("top-advertisers", top)):
    with open(f"data/{name}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(name, len(rows))
