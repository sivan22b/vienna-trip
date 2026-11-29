# וינה בחג המולד 🎄

אפליקציית טיול פשוטה (PWA) לווינה, 21-30 בדצמבר 2026. HTML/CSS/JS בלבד, בלי שרת ובלי שלב בנייה.

**כתובת:** https://sivan22b.github.io/vienna-trip/

![צילום מסך](docs/screens/redesign.png)

## מה יש בפנים

| מקום בריפו | מה זה |
|---|---|
| `index.html`, `style.css`, `app.js` | האפליקציה עצמה |
| `data.json` | הנתונים ההתחלתיים: מקומות, רשימת קניות, המלון בהרים, תאריכי הטיול |
| `sw.js`, `manifest.webmanifest`, `icons/` | עבודה אופליין והתקנה למסך הבית |
| `fonts/`, `img/`, `vendor/leaflet/` | גופנים, קישוטים ומפה, שמורים מקומית כדי שיעבדו בלי אינטרנט |
| `tools/build_data.py` | הסקריפט שמייצר את `data.json` ואת `docs/summary.md`. כאן עורכים את הנתונים |
| `docs/summary.md` | טבלת כל ההמלצות לפי קטגוריות (נוצרת מהסקריפט) |
| `docs/claude-code-prompt.md` | פרומפט לבניית האפליקציה מאפס ב-Claude Code |
| `docs/screens/` | צילומי מסך |

הלשוניות: כל המקומות, מועדפים ♥, קטגוריות, מפה, מזג אוויר (עם המלצות לבוש בשכבות), רשימת קניות, המלון בהרים. כפתור "הוצאות €" בכותרת: הוצאות ביורו עם המרה לשקלים, מי שילם וחלוקה 50/50.

## העלאה ל-GitHub Pages

1. ב-GitHub: **Settings ← Pages**.
2. תחת Source בוחרים **Deploy from a branch**, ענף `main`, תיקייה `/ (root)`, ושומרים.
3. אחרי דקה או שתיים האתר עולה בכתובת `https://<שם-המשתמש>.github.io/<שם-הריפו>/`.
4. בטלפון: פותחים את הכתובת. באייפון ב-Safari: שיתוף ← "הוספה למסך הבית". באנדרואיד ב-Chrome: תפריט ⋮ ← "התקנת אפליקציה".

כל מיזוג ל-`main` מתעדכן באתר תוך דקה או שתיים.

## עריכת הנתונים

הנתונים נערכים ב-`tools/build_data.py`, לא ישירות ב-`data.json`:

- **מקום חדש:** מוסיפים שורה בסוף הרשימה `P`. כך המספרים (id) של המקומות הקיימים לא משתנים, והאפליקציה מוסיפה את המקום החדש לטלפונים שכבר מותקנים בלי לגעת בשינויים שלכם.
- **מחיקת מקום:** מוסיפים את השם שלו ל-`REMOVED` (לא מוחקים מ-`P`). הוא יימחק גם מהטלפונים.
- **רשימת קניות:** הרשימה `SHOPPING`. פריט חדש מקבל id חדש (`s19`, `s20`...), ולא משתמשים שוב ב-id ישן.
- **המלון בהרים:** המשתנה `HOTEL`.

אחר כך:

```bash
python3 tools/build_data.py   # מעדכן את data.json ואת docs/summary.md
```

ומעלים את `VERSION` ב-`sw.js` (למשל מ-`v17` ל-`v18`), אחרת טלפונים שכבר התקינו את האפליקציה ימשיכו להציג את הגרסה הישנה.

## גיבוי ושחזור של הנתונים שבטלפון

כל מה שעושים באפליקציה (ביקרנו, מועדפים, מקומות שהוספתם, הוצאות, קניות, סימונים במלון) נשמר **רק בטלפון** ולא בגיטהאב. כדי לגבות:

1. ⚙️ הגדרות ← **ייצוא קובץ**. נוצר קובץ JSON אחד עם הכל. אפשר לשלוח אותו בוואטסאפ, למייל או לשמור ב-Drive.
2. לשחזור או להעברה לטלפון אחר: ⚙️ הגדרות ← **ייבוא**, בוחרים את הקובץ, ואז:
   - **מיזוג:** מוסיף ומעדכן בלי למחוק (מתאים לסנכרון בין שני טלפונים).
   - **החלפה:** מחליף את מה שיש בטלפון בתוכן הקובץ.

כדאי לייצא גיבוי מדי פעם במהלך הטיול, במיוחד לפני מחיקת היסטוריית הדפדפן או החלפת טלפון.

## שכפול לטיול חדש

1. בדף הריפו לוחצים **Fork** (או Use this template), ונותנים שם חדש, למשל `paris-trip`.
2. ב-`tools/build_data.py` מחליפים את הרשימות `P`, `SHOPPING`, `HOTEL`, את `REMOVED` (לרוב מרוקנים), ואת `meta`: עיר, תאריכים, ימים מחוץ לעיר (`away`) וקטגוריות. מריצים את הסקריפט.
3. ב-`app.js` מעדכנים את הדברים שקבועים בקוד: `VIENNA` (מרכז המפה ומזג האוויר), `TZ` (אזור זמן), שמות המשלמים (`payers`), ומפתחות ה-localStorage שמתחילים ב-`vienna.` (כדי שלא יתערבבו עם האפליקציה הזו אם שתיהן באותו טלפון).
4. ב-`index.html` וב-`manifest.webmanifest`: כותרת ושם האפליקציה. ב-`style.css`: צבעים בראש הקובץ, אם רוצים מראה אחר.
5. מפעילים GitHub Pages כמו למעלה.

הכי פשוט: לפתוח את Claude Code בריפו החדש ולבקש "תתאים את האפליקציה לטיול ל-<עיר> בתאריכים...". אם רוצים לבנות מאפס, יש פרומפט מלא ב-[`docs/claude-code-prompt.md`](docs/claude-code-prompt.md).

---

## English (short)

A static Hebrew RTL PWA for a Christmas trip to Vienna (21-30 Dec 2026). No build step, no backend. Live at https://sivan22b.github.io/vienna-trip/.

- **Deploy:** Settings → Pages → Deploy from branch `main`, folder `/ (root)`.
- **Edit seed data:** edit `tools/build_data.py` (append places to `P`, remove via `REMOVED`, `SHOPPING`, `HOTEL`), run `python3 tools/build_data.py` (writes `data.json` and `docs/summary.md`; set `OUT_DIR` to write elsewhere), then bump `VERSION` in `sw.js`.
- **User data** (visited, favorites, own places, expenses, shopping, hotel checks) lives only in the phone's localStorage. Back it up with Settings → Export (one JSON file) and restore with Import (merge or replace).
- **New trip:** fork the repo, replace the data in `tools/build_data.py`, update `VIENNA`, `TZ`, payer names and the `vienna.*` localStorage keys in `app.js`, the title in `index.html` / `manifest.webmanifest`, then enable Pages. `docs/claude-code-prompt.md` has a full prompt to rebuild the app from scratch with Claude Code.
- Map: Leaflet + OpenStreetMap. Weather: Open-Meteo. EUR→ILS: frankfurter.app / open.er-api.com.
