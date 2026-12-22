# Map data sources and licenses

This site draws a world map for any selected year. Borders come from open datasets bundled in this repository. Nothing is fetched from a map-tile server at runtime.

## Cliopatria (historical polities)

- Dataset: Cliopatria, Seshat Global History Databank
- Coverage: worldwide political entities from 3400 BCE to 2024 CE
- License: CC BY 4.0, [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)
- Project: https://github.com/Seshat-Global-History-Databank/cliopatria
- Paper: Bennett, James S., et al. “Cliopatria — A geospatial database of world-wide political entities from 3400 BCE to 2024 CE.” *Scientific Data* (2025). https://doi.org/10.1038/s41597-025-04516-9
- What this repository changed: geometries were simplified for world-scale display; coordinates were rounded to 0.01 degree and delta-encoded; overlay “wrapper” polygons were dropped when member polygons already covered the same grouping; unused fields were removed. The processed file is `data/borders.json`.

Cliopatria itself warns that these maps are one reconstruction. Borders, names, and dates are often disputed, especially before the modern state system. This site repeats that warning on the map.

## Natural Earth (coastlines)

- Dataset: Natural Earth 1:110m land
- License: public domain
- Source: https://www.naturalearthdata.com/
- What this repository changed: simplified and rounded for world-scale display. File: `data/land.json`.

Natural Earth coastlines are modern. Rivers, lakes, and shorelines have changed over millennia. Overlaying ancient polities on a modern coastline is a convenience, not a claim that the physical world looked the same.

## What the year map does with these files

For a selected year, the page keeps every Cliopatria polity whose FromYear–ToYear range includes that year. If the year is after 2024, the 2024 snapshot is shown and labeled. If the year is before 3400 BCE, the map shows land only and says the polity dataset does not reach that far.

Colors group members of a larger empire when Cliopatria records a `MemberOf` relationship. The grouping is a reading aid, not a legal description of sovereignty.
