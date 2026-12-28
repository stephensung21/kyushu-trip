# Kyushu 11-day loop

Trip planner for an 11-day road trip around Kyushu: Fukuoka, Yufuin, Kurokawa, Aso, Takachiho, Unzen and Nagasaki.

- Zoomable map with road-following routes, main roads and city streets
- Day-by-day plan with categories (food, entertainment, shopping, sightseeing)
- Add, remove and pin your own places; notes for each day and for the whole trip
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

## Saving on GitHub Pages

Opened with a trip key in the link (`#k=...`), the page saves places, notes and settings to Firebase Firestore under `trips/<key>/`. The live site has the owner's trip key built in, on purpose, so the plain address opens that trip. Anyone who finds the site or this repo can read and edit it. Elsewhere (such as localhost), without a key in the link, data stays in the browser. **Copy trip link** on the page copies the full link for sharing. On claude.ai the page uses Claude's own database instead.

Firestore rules (Firestore → Rules):

```
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /trips/{key}/{col}/{id} {
      allow read, write: if key.size() >= 24
        && col in ['places', 'notes', 'hidden', 'settings', 'flights'];
    }
  }
}
```

## Place lookup

On claude.ai, **Find** asks Claude. Elsewhere it sends the search text to [Photon](https://photon.komoot.io) (venues, OpenStreetMap data) and the [GSI address search](https://msearch.gsi.go.jp/address-search/AddressSearch) (Japanese street addresses). Neither needs a key.

## Routes between your own places

Drag places by the ⠿ handle to set the visiting order. A day that has never been dragged goes nearest first. Each scheduled place with a location has a travel mode: Auto, Walk, Bus or Car. **Route my places** then routes that day using [OSRM](https://project-osrm.org) (driving) and [FOSSGIS](https://routing.openstreetmap.de) (walking). Auto walks up to 1.5 km and drives beyond that. Bus follows the driving route, because there is no free bus routing for Japan. Only coordinates are sent. Routes are saved with the trip as `settings/route-<day>`.

## Data

Road and street data © OpenStreetMap contributors, available under the ODbL.
