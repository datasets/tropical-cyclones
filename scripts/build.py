"""Build data/*.csv from the IBTrACS file in raw/ (run scripts/fetch.sh first).

One row per storm (main tracks only), with peak wind and lowest pressure from the US
agencies' estimates (USA_WIND, 1-minute sustained, knots), which give one consistent
scale across basins; plus storm counts per basin and season.
"""
import csv, os
from collections import Counter, defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
RAW, D = os.path.join(ROOT, "raw", "ibtracs.since1980.list.v04r01.csv"), os.path.join(ROOT, "data")
BASINS = {"NA": "North Atlantic", "EP": "Eastern North Pacific", "WP": "Western North Pacific", "NI": "North Indian",
          "SI": "South Indian", "SP": "South Pacific", "SA": "South Atlantic"}


# USA_STATUS codes for stages when the system was not a tropical (or subtropical) cyclone: extratropical, post-tropical,
# low, wave, disturbance, inland, monsoon depression. Winds in these stages do not count towards peak strength, as in
# NOAA's own season totals. Blank or unknown (XX) status is kept: it is common outside the Atlantic and eastern Pacific.
NOT_TROPICAL = {"EX", "ET", "PT", "LO", "WV", "DB", "IN", "MD"}


def category(kt):
    """Saffir-Simpson category from 1-minute wind in knots (0 = tropical storm, -1 = depression)."""
    if kt is None:
        return None
    for cat, lo in ((5, 137), (4, 113), (3, 96), (2, 83), (1, 64), (0, 34)):
        if kt >= lo:
            return cat
    return -1


num = lambda v: float(v) if v.strip() not in ("", " ") else None
storms = {}
with open(RAW, newline="", encoding="utf-8") as f:
    r = csv.reader(f)
    hdr = next(r)
    next(r)  # units row
    ix = {h: i for i, h in enumerate(hdr)}
    for row in r:
        if row[ix["TRACK_TYPE"]] != "main":
            continue
        sid = row[ix["SID"]]
        s = storms.get(sid)
        if s is None:
            s = storms[sid] = {"sid": sid, "season": int(row[ix["SEASON"]]), "basin": row[ix["BASIN"]], "name": row[ix["NAME"]].strip(),
                               "start": row[ix["ISO_TIME"]], "end": row[ix["ISO_TIME"]], "wind": None, "pres": None, "landfall": False, "basins": set()}
        s["end"] = row[ix["ISO_TIME"]]
        s["basins"].add(row[ix["BASIN"]])
        w, p = num(row[ix["USA_WIND"]]), num(row[ix["USA_PRES"]])
        if row[ix["USA_STATUS"]].strip() in NOT_TROPICAL:
            w = None
        if w is not None and (s["wind"] is None or w > s["wind"]):
            s["wind"] = w
        if p is not None and (s["pres"] is None or p < s["pres"]):
            s["pres"] = p
        lf = row[ix["LANDFALL"]].strip()
        if lf not in ("", " ") and float(lf) == 0:
            s["landfall"] = True

# The latest season is still in progress (its storms exist mostly as provisional tracks): leave it out.
last_season = max(s["season"] for s in storms.values())
storms = {k: s for k, s in storms.items() if s["season"] < last_season}
with open(os.path.join(D, "storms.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["sid", "season", "basin", "basin_name", "name", "start", "end", "peak_wind_kt", "min_pressure_mb", "peak_category", "landfall", "basins_crossed"])
    for s in sorted(storms.values(), key=lambda s: s["start"]):
        cat = category(s["wind"])
        w.writerow([s["sid"], s["season"], s["basin"], BASINS.get(s["basin"], s["basin"]), "" if s["name"] == "NOT_NAMED" else s["name"],
                    s["start"][:10], s["end"][:10], "" if s["wind"] is None else int(s["wind"]), "" if s["pres"] is None else int(s["pres"]),
                    "" if cat is None else cat, "true" if s["landfall"] else "false", " ".join(sorted(s["basins"]))])

counts = defaultdict(Counter)
for s in storms.values():
    cat = category(s["wind"])
    if cat is None or cat < 0:
        continue
    for key in (s["basin"], "GLOBAL"):
        c = counts[(s["season"], key)]
        c["storms"] += 1
        c["hurricanes"] += cat >= 1
        c["major"] += cat >= 3
        c["cat45"] += cat >= 4
with open(os.path.join(D, "storms-per-season.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["season", "basin", "basin_name", "storms", "hurricanes", "major_hurricanes", "category_4_5"])
    for (season, b), c in sorted(counts.items()):
        w.writerow([season, b, "Global" if b == "GLOBAL" else BASINS.get(b, b), c["storms"], c["hurricanes"], c["major"], c["cat45"]])
print(len(storms), "storms; left out season", last_season)
