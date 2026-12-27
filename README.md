Punxsutawney Phil has been right about half the time since 1895, no better than a coin toss, and only 7 times in the 21 years since 2006. In 2026 he called six more weeks of winter; February and March were the warmest in the contiguous United States in NOAA's series, which starts in 1895. This dataset has Phil's recorded calls since 1886 (ten early years have none), from Wikipedia's table of his predictions, alongside NOAA's February-March average temperature for the contiguous US and whether the season matched his call.

## What stands out

- **A coin toss.** Phil's call matched the season in 64 of 126 years with both a call and a temperature (51%).
- **He nearly always calls winter.** 109 of his 129 recorded calls were six more weeks of winter. Those were right 50 times in 107 years; his 19 early-spring calls were right 14 times, most of them in recent, warmer decades.
- **Worse lately.** Since 2006 he has been right 7 times in 21 years. In 2026 he called winter and February-March averaged 45.5 °F, 7.9 °F above the 1901-2000 average and the warmest since 1895.

## Data

`data/groundhog-day.csv`: one row per year since 1886, with Phil's call, whether he saw his shadow, the contiguous-US February-March average temperature (from 1895), its difference from the 1901-2000 average, and whether the call was right.

## Caveats

- **Our definition of right.** A call counts as right when the contiguous-US February-March average was below the 1901-2000 average after a "winter" call, or above it after an "early spring" call. NOAA scores the calls in its own way, so its tallies can differ; Phil forecasts for no particular place.
- **The calls come from Wikipedia's table,** which cites the Stormfax almanac and press reports; ten early years have no record.
- **Temperatures start in 1895,** so the three calls recorded before then (1887, 1888 and 1890) have no score, and the first scored call is 1898. 1942 (a partial shadow) and 1943 (no appearance) are not scored either.
- **Near-ties count.** In 1909, 1940 and 2010 the season was only 0.02-0.03 °F above average, so those winter calls count as wrong; the tally would be at most 67 of 126 otherwise.

## Source and licence

Phil's calls: English Wikipedia, [Punxsutawney Phil](https://en.wikipedia.org/wiki/Punxsutawney_Phil), "Historical predictions" table, revision in `archive/wikipedia-source.json`, retrieved 19 December 2026. Temperatures: NOAA National Centers for Environmental Information, [Climate at a Glance](https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/national/time-series/110/tavg/2/3/1895-2026), contiguous US, February-March average temperature, 1895-2026, retrieved 19 December 2026. Both are archived in `archive/`.

The calls are facts, compiled here from Wikipedia text licensed CC BY-SA 4.0, so this table is shared under CC BY-SA 4.0: credit "Wikipedia contributors, Punxsutawney Phil" and NOAA NCEI. NOAA's temperatures are in the public domain.

Changes made here: each year's call read from the colour of its cell in Wikipedia's table, joined to NOAA's temperatures, and the 1901-2000 average and right-or-wrong flag computed.

## Upkeep

Frozen snapshot (calls to 2026). After each 2 February, `scripts/fetch.py` re-downloads the Wikipedia table and NOAA series and `scripts/build.py` rebuilds `data/`.
