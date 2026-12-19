# Fact check: groundhog-day

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks: in `archive/punxsutawney-phil-wikitext.txt`, the "Historical predictions" table has 141 year cells 1886-2026 (azure 109, gold 20, grey 10, salmon 1, silver 1; legend below the table). In `archive/noaa-contiguous-us-feb-mar-tavg.csv`, the 1901-2000 mean of the YYYY03 values is 37.66 °F; 2026 45.53 (the maximum since 1895). Right calls 64 of 126 (1895-2026, winter or spring calls); since 2006 7 of 21; winter calls right 50 of 107; spring calls right 14 of 19.

Claims not in the data: the licence (Wikipedia CC BY-SA 4.0; NOAA public domain).
