Women make up 31% of the world's researchers, a share that has barely moved in a decade (30% in 2013). It varies widely: women are close to half of researchers in Central Asia, Northern Africa and Latin America, but under a quarter in East Asia, where Japan (19%) and Korea (24%) have some of the lowest shares among large research countries. This dataset gives the share of researchers who are women in each country, every year with data from 1996 to 2025, with world and regional figures, from the UNESCO Institute for Statistics.

## What stands out

- **Parity is common in some regions.** Of the 103 countries with a figure since 2020, 45 have 45% or more women researchers, many of them in Central Asia, the Caucasus, the Balkans and Latin America; Myanmar (77%) and Kyrgyzstan (63%) are highest.
- **The big research economies trail.** Germany (30%), France (31%) and Japan (19%) are below the world figure; the UK (39%, 2017) and Russia (38%) are above it.
- **The lowest shares are in parts of Africa**: Togo (12%), Comoros (12%) and Chad (3%, 2018).
- **Some of the largest research countries are missing**: UIS has no figures for the US, China, India or Brazil.

## Data

- `data/regions.csv`: the world and UN SDG regions and groups, for 2013 and 2023 (the years UIS publishes).
- `data/latest.csv`: each country's latest year and share, highest first (154 countries).
- `data/countries.csv`: one row per country and year with a figure (about 2,000 rows), 1996 to 2025.

Researchers are counted by headcount, so part-time researchers count fully; the figures cover business, government, universities and non-profits. Coverage is patchy: many countries report only some years, and a country's latest figure can be several years old, so check the year. UIS marks some figures as national or UIS estimates.

## Source and licence

UNESCO Institute for Statistics, female researchers as a percentage of total researchers (headcount), indicator FRESP.THC, from the [UIS data API](https://api.uis.unesco.org/api/public/data/indicators?indicator=FRESP.THC) (also in the [UIS Data Browser](https://databrowser.uis.unesco.org/)). UIS data are available under a Creative Commons Attribution-ShareAlike licence. Please credit the UNESCO Institute for Statistics.

## Upkeep

Updated monthly. A scheduled job (`scripts/build.py`) fetches the indicator from the UIS API, rebuilds the files and commits them when the data has changed, after a data check.
