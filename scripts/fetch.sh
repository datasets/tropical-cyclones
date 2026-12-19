#!/bin/sh
# Download IBTrACS v04r01 (all storms since 1980, 145 MB) into raw/ (not committed) and record its checksum.
set -e
cd "$(dirname "$0")/.."
mkdir -p raw
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
url=https://www.ncei.noaa.gov/data/international-best-track-archive-for-climate-stewardship-ibtracs/v04r01/access/csv/ibtracs.since1980.list.v04r01.csv
curl -fsSL -A "$ua" "$url" -o raw/ibtracs.since1980.list.v04r01.csv
printf '%s  %s\n%s\n' "$(shasum -a 256 raw/ibtracs.since1980.list.v04r01.csv | cut -d' ' -f1)" ibtracs.since1980.list.v04r01.csv "$url" > archive/RAW-SHA256.txt
