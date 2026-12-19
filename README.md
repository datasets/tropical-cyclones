Are tropical cyclones (hurricanes, typhoons and cyclones) becoming more common, or stronger? This dataset lists every tropical cyclone recorded worldwide since 1980, about 4,900 of them, with its peak wind, lowest pressure and whether it crossed land, and counts storms of each strength by ocean basin and season, from NOAA's International Best Track Archive for Climate Stewardship (IBTrACS).

## What stands out

- **The number of storms has changed little.** The world has about 85 to 90 tropical storms a season: 83 a season in the 1980s and 92 in 2016-2025.
- **More of them reach the top categories.** About 19 storms a season reached Category 4 or 5 in 2016-2025, against 10 in the 1980s, so about one storm in five now reaches that strength against one in eight then. Part of the rise reflects better satellite estimates of storm strength since the 1980s, but research also links it to warming oceans.
- **The Western Pacific is the busiest basin.** It has about 25 tropical storms a season, ahead of the Eastern Pacific (18) and the South Indian Ocean (16); the North Atlantic has about 14.
- **The strongest storm on record was Patricia.** It reached 185 knots (about 215 mph) and 872 millibars off Mexico in October 2015.

## Data

- `data/storms-per-season.csv`: for each season and basin (and globally), the number of storms reaching tropical-storm strength, hurricane or typhoon strength, Category 3 or more, and Category 4 or 5.
- `data/storms.csv`: one row per storm: identifier, season, basin where it formed, name, first and last observation, peak wind, lowest pressure, peak category, whether the track crossed land and the basins it passed through.

Winds are 1-minute sustained winds in knots; categories follow the Saffir-Simpson scale. Southern hemisphere seasons are named after the year they end.

## Method and caveats

IBTrACS combines the best tracks of the world's forecast centres. Agencies measure wind differently (1-minute or 10-minute averages), so this dataset uses the US agencies' estimates (the National Hurricane Center, Central Pacific Hurricane Center and Joint Typhoon Warning Center), which cover every basin on one scale; other agencies' figures for the same storm can be lower. Satellite methods for estimating intensity have improved since 1980, which makes early storms' peak winds less certain and can inflate apparent trends in the strongest storms. The most recent seasons include provisional tracks that are revised when agencies finalise them. Only the main track of each storm is used. The file retrieved ends in April 2026, so 2026 is not included in the counts.

## Source and licence

NOAA National Centers for Environmental Information, [IBTrACS](https://www.ncei.noaa.gov/products/international-best-track-archive) version 4r01, all storms since 1980 (CSV, 145 MB), retrieved 19 December 2026; the raw file is not stored here, but its checksum and address are in `archive/`. NOAA data are a work of the US federal government, in the public domain in the United States. Cite as: Knapp, K. R., M. C. Kruk, D. H. Levinson, H. J. Diamond and C. J. Neumann (2010), The International Best Track Archive for Climate Stewardship (IBTrACS), Bulletin of the American Meteorological Society 91, 363-376; and Gahtan, J., K. R. Knapp, C. J. Schreck, H. J. Diamond, J. P. Kossin and M. C. Kruk (2024), IBTrACS Project, Version 4r01, NOAA NCEI, doi:10.25921/82ty-9e16.

## Upkeep

Frozen snapshot of 19 December 2026. `scripts/fetch.sh` downloads the IBTrACS file into `raw/` and `scripts/build.py` rebuilds the CSVs.
