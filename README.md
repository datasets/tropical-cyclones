Are tropical cyclones (hurricanes, typhoons and cyclones) becoming more common, or stronger? This dataset lists every tropical cyclone recorded worldwide from the 1980 to the 2025 season, about 4,900 systems of which about 4,000 reached tropical-storm strength, with its peak wind, lowest pressure and whether it crossed land, and counts storms of each strength by ocean basin and season, from NOAA's International Best Track Archive for Climate Stewardship (IBTrACS).

## What stands out

- **The number of storms has changed little.** The world has about 85 to 90 tropical storms a season: 83 a season in the 1980s and 92 in 2016-2025, and part of that small rise comes from gaps in the early records.
- **The strongest storms stepped up after the 1980s.** About 10 storms a season reached Category 4 or 5 in the 1980s; since the 1990s it has been about 18, roughly one storm in five. Much of that step reflects how storms were measured: satellite estimates of strength were still crude in the 1980s and aircraft stopped flying into Western Pacific typhoons in 1987. Research also finds that warming oceans have raised the share of the strongest storms.
- **The Western North Pacific is the busiest basin.** It averaged about 25 tropical storms a season in 1980-2025, ahead of the Eastern North Pacific (18) and the South Indian Ocean (15). The North Atlantic averaged about 14, but has doubled from 9 a season in the 1980s to 18 in 2016-2025.
- **Patricia had the highest winds on record.** It reached 185 knots (about 215 mph) off Mexico in October 2015, with a central pressure of 872 millibars, the lowest since 1980 (Typhoon Tip reached 870 in 1979).

## Data

- `data/storms-per-season.csv`: for each season and basin (and globally), the number of storms reaching tropical-storm strength, hurricane or typhoon strength, Category 3 or more, and Category 4 or 5.
- `data/storms.csv`: one row per storm: identifier, season, basin where it formed, name, first and last observation, peak wind, lowest pressure, peak category, whether the track touched land at any stage (including as a depression or over small islands) and the basins it passed through.

Winds are 1-minute sustained winds in knots; categories follow the Saffir-Simpson scale. Southern hemisphere seasons are named after the year they end.

## Method and caveats

IBTrACS combines the best tracks of the world's forecast centres. Agencies measure wind differently (1-minute or 10-minute averages), so this dataset uses the US agencies' estimates (the National Hurricane Center, Central Pacific Hurricane Center and Joint Typhoon Warning Center), which cover all basins on one scale; other agencies' figures for the same storm can be lower. About 425 systems have no US wind estimate; they are listed in `storms.csv` with blank wind and left out of the counts. About 110 of them reached tropical-storm strength on other agencies' winds, about 5 a season in the 1980s against 2 now, mostly in the South Pacific and South Indian Ocean, so the counts understate early seasons a little. Winds count only while a system was tropical or subtropical, as in NOAA's own season totals, so a storm that reached hurricane force after turning into an ordinary winter-type low is not counted as a hurricane. A storm that crosses from one basin to another is counted once, where it formed: Bonnie (2022) is an Atlantic hurricane here, though it became one only in the Pacific. Satellite methods for estimating intensity have improved since 1980, which makes early storms' peak winds less certain and inflates apparent trends in the strongest storms. Only finalised (main) tracks are used: the file retrieved runs to December 2026, but storms after April 2026 exist only as provisional tracks, so the 2026 season is left out, and a few 2025 tracks may still be revised. The Eastern North Pacific basin includes the Central Pacific.

## Source and licence

NOAA National Centers for Environmental Information, [IBTrACS](https://www.ncei.noaa.gov/products/international-best-track-archive) version 4r01, all storms since 1980 (CSV, 145 MB), retrieved 26 December 2026; the raw file is not stored here, but its checksum and address are in `archive/`. NOAA data are a work of the US federal government, in the public domain in the United States. Cite as: Knapp, K. R., M. C. Kruk, D. H. Levinson, H. J. Diamond and C. J. Neumann (2010), The International Best Track Archive for Climate Stewardship (IBTrACS), Bulletin of the American Meteorological Society 91, 363-376; and Gahtan, J., K. R. Knapp, C. J. Schreck, H. J. Diamond, J. P. Kossin and M. C. Kruk (2024), International Best Track Archive for Climate Stewardship (IBTrACS) Project, Version 4r01, all storms since 1980, NOAA National Centers for Environmental Information, doi:10.25921/82ty-9e16, accessed 26 December 2026.

## Upkeep

Frozen snapshot of 26 December 2026. `scripts/fetch.sh` downloads the IBTrACS file into `raw/` and `scripts/build.py` rebuilds the CSVs.
