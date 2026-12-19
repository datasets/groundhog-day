"""Build data/groundhog-day.csv: Punxsutawney Phil's call each year joined to the contiguous-US February-March
average temperature (NOAA).

Phil's calls are read from the colour of each year's cell in Wikipedia's predictions table (legend: azure = six more
weeks of winter, gold = early spring, grey = no record, silver = no appearance, salmon = 1942 "war clouds").
A call counts as right when the February-March average temperature was below the 1901-2000 average after a
"winter" call, or above it after an "early spring" call (NOAA's Climate at a Glance uses the 1901-2000 base).

    python3 scripts/build.py
"""
import csv, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
CALLS = {"azure": "Six more weeks of winter", "gold": "Early spring", "grey": "No record", "silver": "No appearance",
         "salmon": "Partial shadow (war clouds)"}


def main():
    t = (ROOT / "archive" / "punxsutawney-phil-wikitext.txt").read_text()
    i = t.index("==Historical predictions==")
    table = t[i:t.index("|}", i)]
    calls = {int(y): CALLS[c] for c, y in re.findall(r'background:\s*([a-z]+);?"\s*\|\s*(\d{4})', table)}
    years = sorted(calls)
    assert years == list(range(years[0], years[-1] + 1)), "gap in years"
    temps = {}
    for line in (ROOT / "archive" / "noaa-contiguous-us-feb-mar-tavg.csv").read_text().splitlines():
        m = re.match(r"^(\d{4})03,(-?[\d.]+)", line)
        if m:
            temps[int(m[1])] = float(m[2])
    base = sum(temps[y] for y in range(1901, 2001)) / 100
    rows = []
    for y in years:
        c = calls[y]
        temp = temps.get(y)
        anomaly = round(temp - base, 2) if temp is not None else ""
        if temp is None or c not in ("Six more weeks of winter", "Early spring"):
            right = ""
        else:
            right = "true" if (c == "Early spring") == (temp > base) else "false"
        rows.append({"year": y, "phil_call": c, "shadow": {"Six more weeks of winter": "true", "Early spring": "false"}.get(c, ""),
                     "feb_mar_temp_f": temp if temp is not None else "", "feb_mar_anomaly_f": anomaly, "phil_right": right,
                     "verdict": {"true": "Phil right", "false": "Phil wrong"}.get(right, "")})
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / "groundhog-day.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(len(rows), "years; base", round(base, 2))


if __name__ == "__main__":
    main()
