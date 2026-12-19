"""Download Punxsutawney Phil's predictions table (English Wikipedia wikitext, with the revision id) and NOAA's
contiguous-US February-March average temperature series (Climate at a Glance) into archive/.

    python3 scripts/fetch.py
"""
import json, pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
WIKI = "https://en.wikipedia.org/w/api.php?action=parse&page=Punxsutawney_Phil&prop=wikitext|revid&format=json&formatversion=2"
NOAA = "https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/national/time-series/110/tavg/2/3/1895-2100/data.csv"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "datahub.io data bot"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main():
    p = json.loads(get(WIKI))["parse"]
    if "Historical predictions" not in p["wikitext"]:
        raise SystemExit("Wikipedia page has no Historical predictions section")
    (ROOT / "archive" / "punxsutawney-phil-wikitext.txt").write_text(p["wikitext"])
    (ROOT / "archive" / "wikipedia-source.json").write_text(json.dumps(
        {"page": "Punxsutawney_Phil", "revid": p["revid"], "url": f"https://en.wikipedia.org/w/index.php?title=Punxsutawney_Phil&oldid={p['revid']}"}, indent=2))
    body = get(NOAA)
    if b"February-March Average Temperature" not in body:
        raise SystemExit("unexpected NOAA response")
    (ROOT / "archive" / "noaa-contiguous-us-feb-mar-tavg.csv").write_bytes(body)
    print("fetched revision", p["revid"])


if __name__ == "__main__":
    main()
