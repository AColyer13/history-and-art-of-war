# The History and Art of War

A static GitHub Pages site: a year-by-year world map of wars, borders, and noteworthy events, with readings on how warfare and strategy developed.

Intended URL: https://acolyer13.github.io/history-and-art-of-war/

## What it does

- Choose any year from 3400 BCE to 2026 CE with a slider or by typing a year.
- Borders and empires change with the year, using bundled Cliopatria data.
- The side panel lists wars, campaigns, battles, alliances, and other events for that year.
- Some events include earlier causes and later outcomes. Later outcomes are labeled and linked to the later year.
- History and art pages cover technology, strategy, thinkers, and the human cost of war, across world regions.

## Build

```bash
node scripts/build.js
node scripts/check.js
```

The built site is written to `_site/`. Open it with any static server. The map loads `data/borders.json` and `data/land.json` from the same origin.

## Data

Historical polities: Cliopatria, Seshat Global History Databank, CC BY 4.0.  
Coastlines: Natural Earth 110m land, public domain.  
Details and the changes made here: `data/SOURCES.md`.

Borders in early periods are uncertain. The map says so.

## Hosting

Pull requests run build and check only. A fallback workflow publishes the built site to the `gh-pages` branch on pushes to `main`. GitHub Pages itself is not enabled by this repository’s automation.

## Care

War is treated as a historical fact with a human cost. The site does not glorify conquest and does not give operational instructions. No analytics, cookies, or third-party scripts or fonts.
