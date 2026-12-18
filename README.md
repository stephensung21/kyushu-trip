# Kyushu 11-day loop

Trip planner for an 11-day road trip around Kyushu: Fukuoka, Yufuin, Kurokawa, Aso, Takachiho, Unzen and Nagasaki.

- Zoomable map with road-following routes, main roads and city streets
- Day-by-day plan with categories (food, entertainment, shopping, sightseeing)
- Add, remove and pin your own places; notes for each day
- Key dates and booking info dialog

## Files

- `index.html` – the whole page (HTML, CSS and JS, routes inlined)
- `land.json` – Kyushu coastline and prefecture outlines
- `roads.json` – major roads
- `streets/*.json` – local streets around each stop, loaded when zoomed in
- `scripts/` – Python scripts used to build the map data
  - `mkgeo.py` – clip and simplify the coastline GeoJSON
  - `getosm.py` – download roads from the OpenStreetMap Overpass API
  - `roads.py` – simplify and project roads
  - `route.py` – fetch driving routes from OSRM (output in `routes.json`)

## Running locally

Serve the folder, for example:

```
python -m http.server 8000
```

Then open http://localhost:8000. Saved places and notes use the browser's localStorage when run locally.

## Data

Road and street data © OpenStreetMap contributors, available under the ODbL.
