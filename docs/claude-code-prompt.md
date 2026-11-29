# פרומפט לקלוד קוד: אפליקציית הטיול לווינה

**איך משתמשים:** הדרך הקלה היא לשכפל את הריפו הזה (ראו README). הפרומפט הזה מיועד למקרה שרוצים לבנות את האפליקציה מאפס: פותחים את Claude Code בתיקייה ריקה, שמים בה את `data.json` מהריפו (או אחד חדש שנוצר עם `tools/build_data.py`), ומדביקים את הטקסט שבתוך הבלוק למטה. לטיול אחר מחליפים בו את העיר, התאריכים ושמות המשתתפים.
אם רוצים רק לתקן או להוסיף משהו לאפליקציה הקיימת, פותחים את Claude Code בתיקיית הריפו ומבקשים את השינוי הספציפי, בלי כל הפרומפט.

```text
Build a simple static PWA for a couple's trip to Vienna, 21-30 December 2026
(24-26 December they are in a mountain area outside Vienna). The data is in
./data.json in this folder (shape: { trip: {start, end, away[]}, categories: {key: hebrewLabel},
places: [ {id, name, category, address, lat, lng, hours, christmas_note, note, source,
gmaps_url, visited, suggested} ], removed_ids: [], shopping: [ {id, text, note, link, img} ],
hotel: {name, url, note, items: [ {id, group, text, note, link} ]} }). Some places have lat/lng = null.

Hard constraints
- Plain HTML/CSS/JS only (no framework, no build step, no backend, no Supabase).
  Files: index.html, style.css, app.js, data.json, manifest.webmanifest, sw.js, icons/.
- Hebrew UI, dir="rtl", lang="he", mobile-first (iPhone width ~390px).
- Look: Wiener Werkstätte (Hoffmann/Moser) in Christmas colors, not a generic app look.
  Fir green (#1f4d36), deep red (#8b1e2b), cream (#f3ead3), paper (#fbf7ec), gold (#b8913a).
  Header on a fine Hoffmann square grid with a red/cream checkerboard strip under it.
  Fonts self-hosted in fonts/: Karantina (display) + IBM Plex Sans Hebrew (body).
  Category marker = small colored square (no emoji badges). Small Christmas ornaments only
  in the phone margins (img/edge-left.svg, edge-right.svg), never behind text.
- Host on GitHub Pages from the main branch root. All paths relative.

Features
1. Tabs (horizontally scrollable chips): All, Shops, Restaurants, Cafes, Museums, Bars,
   Christmas (markets & lit streets), Misc, Map, Weather. Show a count on each category tab.
2. Place cards: name, category badge, address, opening hours, Christmas note (highlighted
   in red), notes, a "navigate in Google Maps" button (use gmaps_url; if empty build
   https://www.google.com/maps/search/?api=1&query=<name + address>), a "visited" toggle
   (visited cards fade + strike-through), a favorite heart toggle (a "Favorites" tab right
   after "All" collects them), and a "show on map" button when coords exist.
3. Places with suggested:true are visually marked (semibold name with a green highlighter). A segmented
   filter: All / Mine / Suggested. Also a search box and "hide visited" checkbox.
4. Add / edit / delete places in the app (floating + button, modal form). All edits are
   stored in localStorage (seeded from data.json on first run). In the edit form, a
   "find coordinates" button that geocodes the address with Nominatim (countrycodes=at).
   Delete needs a second tap to confirm (no window.confirm). On every load, places added
   to data.json after the phone was seeded (id above the highest id seen) are merged in
   automatically without touching the user's edits (store meta.seedMax), and ids listed in
   removed_ids are dropped from phones.
5. Sharing between two phones: Export (one JSON file with places, expenses, shopping list,
   hotel checks and payer names; use navigator.share with a File when
   available so it can go straight to WhatsApp, otherwise download) and Import with a
   choice of Merge (match by id+name or name; keep visited/favorite=true from either side; add new)
   or Replace. Also "reset to original list".
6. Map tab: Leaflet 1.9.4 (vendor it locally under vendor/leaflet so it works offline)
   + OpenStreetMap tiles, colored pin per category (dashed = suggested, faded = visited),
   popup with name/address/hours + navigate link, a clickable legend that toggles
   categories, and a "where am I" button using geolocation.
7. Weather tab: Open-Meteo daily forecast for 20-30.12 (one day before the trip through the end), timezone
   Europe/Vienna. Location is Vienna, except 24-26.12 which use a configurable mountain
   location (settings: search a town with the Open-Meteo geocoding API, default = Vienna).
   Daily vars: weather_code, temperature_2m_max/min, apparent_temperature_max/min,
   precipitation_sum, snowfall_sum, wind_speed_10m_max, wind_gusts_10m_max,
   precipitation_probability_max (forecast only). The forecast API only reaches ~16 days
   ahead: for trip dates beyond that, show the same dates from last year via the
   archive API and label them clearly as "last year, as an estimate".
   For each day: icon + Hebrew description, temps, feels-like, wind, rain/snow, and
   clothing advice for someone who gets cold easily and dresses in layers with thermal
   wear. Base it on feels-like (weighted day/evening, minus a 2° safety margin), with
   levels from "cool" to "very freezing" listing layers (thermal top/bottom, mid layers,
   down coat, hat/gloves/scarf, wool socks, hand warmers), plus extra lines for strong
   wind, snow, rain probability, and a cold evening at the Christmas markets.
   No packing list.
8. Offline: manifest (standalone, theme #1f4d36, 192/512 + maskable icons,
   apple-touch-icon) and a service worker that precaches the app shell, caches map tiles
   cache-first (cap ~600), and never caches Open-Meteo/Nominatim/exchange-rate APIs.
   Bump VERSION in sw.js on every change so phones pick up the new version. The app itself keeps
   the last weather response in localStorage and shows it with an "offline" note.
9. Header: title "וינה בחג המולד" with a countdown ("עוד X ימים" / "יום X מתוך 10").
10. Expenses (a header button "הוצאות €" above the settings button, not a tab): add expenses
   in EUR with date, category, note and who paid (two payers, default names סיון / גוס,
   editable, stored in meta.payers). Each entry saves the EUR→ILS rate at entry time
   (frankfurter.app, fallback open.er-api.com, manual override). Totals in EUR and ILS by day
   and category, per-person totals and a 50/50 settle-up line. localStorage vienna.expenses.v1.
11. Shopping list tab: items {id, text, note, link, img} (link and image URL optional; the
   image loads from the web and is not cached by the service worker), mark bought, edit,
   delete, bulk paste (one item per line, note after " - "). data.json `shopping` seeds the
   items once per phone (remember seen ids in meta.shopSeen). localStorage vienna.shopping.v1.
12. Mountain hotel tab: data.json `hotel` (name, url, note, items grouped by `group`) as a
   checklist of things to do at the hotel, with links. The user can tick items and add their
   own; stored in localStorage vienna.hotel.v1.

Then: test it on a phone-sized viewport (Playwright if available), create a public
GitHub repo named vienna-trip, push, enable GitHub Pages (main, root), and give me the
URL plus short Hebrew instructions for adding it to the home screen on iPhone and Android.
```
