"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
pkg = {
    "name": "groundhog-day",
    "title": "Groundhog Day: Punxsutawney Phil's Forecasts vs the Weather",
    "description": "Punxsutawney Phil has been right about half the time since 1895, no better than a coin toss, and only 7 times in the 21 years since 2006. His call every year since 1886 (six more weeks of winter or an early spring), with the contiguous-US February-March average temperature from NOAA and whether the season matched.",
    "status": "enriched",
    "version": "2026.12.0",
    "keywords": [
        "Groundhog Day predictions", "Punxsutawney Phil accuracy", "Phil shadow every year", "Groundhog Day data",
        "is Punxsutawney Phil right", "February March temperature US", "Groundhog Day 2026", "six more weeks of winter",
        "early spring prediction", "NOAA Climate at a Glance", "groundhog forecast record", "Groundhog Day history",
    ],
    "licenses": [{"name": "CC-BY-SA-4.0", "title": "Phil's calls compiled from English Wikipedia (CC BY-SA 4.0; the calls themselves are facts); temperatures from NOAA (public domain)",
                  "path": "https://creativecommons.org/licenses/by-sa/4.0/"}],
    "sources": [
        {"title": "English Wikipedia, Punxsutawney Phil: Historical predictions table (revision in archive/wikipedia-source.json)", "path": "https://en.wikipedia.org/wiki/Punxsutawney_Phil"},
        {"title": "NOAA National Centers for Environmental Information, Climate at a Glance: contiguous US February-March average temperature", "path": "https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/national/time-series/110/tavg/2/3/1895-2026"},
        {"title": "NOAA, Groundhog Day forecasts and climate history", "path": "https://www.ncei.noaa.gov/news/groundhog-day-forecasts-and-climate-history"},
    ],
    "upkeep": {"mode": "frozen", "snapshot": "2026-12-19"},
    "resources": [{
        "path": "data/groundhog-day.csv", "name": "phil-calls", "title": "Punxsutawney Phil's call and the February-March temperature, every year since 1886",
        "mediatype": "text/csv", "encoding": "utf-8",
        "schema": {"fields": [
            F("year", "integer", "Year (Groundhog Day, 2 February)."),
            F("phil_call", "string", "Phil's call: Six more weeks of winter (he saw his shadow), Early spring, No record, No appearance (1943) or Partial shadow (war clouds) (1942).",
              constraints={"enum": ["Six more weeks of winter", "Early spring", "No record", "No appearance", "Partial shadow (war clouds)"]}),
            F("shadow", "boolean", "True if he saw his shadow, false if not; blank otherwise."),
            F("feb_mar_temp_f", "number", "Contiguous-US average temperature for February and March, °F (NOAA, from 1895)."),
            F("feb_mar_anomaly_f", "number", "Difference from the 1901-2000 February-March average (37.66 °F), °F."),
            F("phil_right", "boolean", "True if the season matched the call: below the 1901-2000 average after a winter call, above it after an early-spring call. Blank without a call or a temperature."),
            F("verdict", "string", "Phil right or Phil wrong, as in phil_right (for the chart).", constraints={"enum": ["Phil right", "Phil wrong"]}),
        ], "primaryKey": ["year"]},
    }],
    "views": [{
        "name": "phil-vs-weather",
        "title": "Punxsutawney Phil is right about half the time, no better than a coin toss",
        "description": "Contiguous-US February-March temperature compared with the 1901-2000 average, °F, each year since 1895, coloured by whether Phil's call matched. He was right in 64 of 126 years, and in 7 of the 21 years since 2006.",
        "resourceName": "phil-calls",
        "specType": "plot",
        "spec": {
            "height": 340, "marginLeft": 45,
            "x": {"tickFormat": "d", "label": None},
            "y": {"grid": True, "label": "February-March temperature vs 1901-2000 average (°F)", "domain": [-7, 9]},
            "color": {"legend": True, "range": ["#c2410c", "#111827"]},
            "marks": [
                {"type": "ruleY", "staticData": [{"y": 0}], "y": "y", "stroke": "#9ca3af"},
                {"type": "dot", "x": "year", "y": "feb_mar_anomaly_f", "fill": "verdict", "r": 3.5, "filter": [{"field": "phil_right", "notNull": True}]},
            ],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
