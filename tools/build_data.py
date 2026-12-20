import json, urllib.parse, os

N = None
# (name, category, address, lat, lng, hours, christmas_note, note, source)
G = "google_list"; FB = "facebook_post"; TT = "tiktok"; IG = "instagram"; U = "sivan_chat"; S = "suggestion"
P = [
# ---------- restaurants ----------
("Shiso Burger 1060","restaurants","1060 Wien (Mariahilf)",N,N,"בדרך כלל צהריים-ערב","","המבורגר ותפריט אסייתי מיוחד",G),
("Rosi","restaurants","Wien",N,N,"","","מומלצת מישלן, יש גם בראנץ'",G),
("Das LOFT","restaurants","Praterstraße 1, 1020 Wien (קומה 18, מלון סופיטל)",48.2126,16.3800,"בוקר, צהריים וערב","כדאי להזמין מקום מראש","מסעדה עם תצפית על כל העיר",G),
("Donburi","restaurants","Wien",N,N,"","","סושי ודונבורי",G),
("Schwein","restaurants","Wien",N,N,"ערב","","בר יפה",G),
("Il Sestante","restaurants","Wien",N,N,"צהריים-ערב","","איטלקית מומלצת מאנטוניה בבית האופרה",G),
("Luftburg Kolarik im Prater","restaurants","Waldsteingartenstraße 128, 1020 Wien",48.2148,16.4000,"כל יום, צהריים-ערב","","מתחם אוכל פתוח בתוך פארק הפראטר",G),
("Miss Saigon | eatery & bar","restaurants","Wien",N,N,"","","וייטנאמית טובה עם עסקיות",G),
("Matcha Komachi","restaurants","Judengasse 11, 1010 Wien",48.2116,16.3743,"צהריים-ערב","","ראמן מומלץ",G),
("Tian Bistro am Spittelberg","restaurants","Schrankgasse 4, 1070 Wien",48.2028,16.3537,"ערב (וצהריים בסופ\"ש)","","ביסטרו צמחוני מומלץ. יש להם גם מסעדת מישלן",G),
("grandma's homemade dumplings","restaurants","Wien",N,N,"","","מקום מומלץ לדאמפלינגס",G),
("ULRICH","restaurants","St.-Ulrichs-Platz 1, 1070 Wien",48.2030,16.3540,"מבוקר עד לילה","","ליד בית הקפה Erich",G),
("CHEZ BERNARD Restaurant et Bar","restaurants","Mariahilfer Straße 71a, 1060 Wien (גג מלון Motto)",48.1980,16.3510,"ערב","כדאי להזמין מקום מראש","מסעדת שף על גג מלון",G),
("Lugeck","restaurants","Lugeck 4, 1010 Wien",48.2091,16.3757,"כל יום, צהריים-ערב","חשוב להזמין מקום","שניצלים",FB),
("Ebi (רשת סושי)","restaurants","Wien (כמה סניפים)",N,N,"","","אכול כפי יכולתך, 16 יורו בצהריים / 25 יורו בערב. טעים, אבל השירות לא נעים ומלחיצים קצת",FB),
("Meissl & Schadn","restaurants","Schubertring 10-12, 1010 Wien",48.2018,16.3762,"כל יום, צהריים-ערב","כדאי להזמין מקום","שניצל וינאי קלאסי (מ-TikTok, נדב בורנשטיין)",TT),
("Five Guys","restaurants","Wien (כמה סניפים)",N,N,"","","המבורגר (מ-TikTok, נדב בורנשטיין)",TT),
# ---------- cafes ----------
("NALTU Wien","cafes","Wien",N,N,"בוקר-צהריים","","ארוחות בוקר/צהריים",G),
("OTOTO Store & Specialty Coffee","cafes","Wien",N,N,"","","קפה ומעדניה, דברים טובים לקחת. תוצרת מהנומה",G),
("Café Sacher","cafes","Philharmoniker Straße 4, 1010 Wien",48.2039,16.3694,"כל יום 8:00-24:00","המלון מקושט מאוד בחג (לפי הפוסט בפייסבוק)","זאכרטורט מומלצת. מופיע גם באינסטגרם של נדב בורנשטיין",G),
("Cafe The Province","cafes","Wien",N,N,"","","שייך לאיראני אוהד ישראל",G),
("NUSS cafe bar","cafes","1090 Wien (הרובע ה-9)",N,N,"","","ברובע 9, הרובע הצרפתי",G),
("Café Central","cafes","Herrengasse 14, 1010 Wien",48.2104,16.3655,"סגור זמנית (לפי גוגל מפות)","לבדוק שוב לפני הנסיעה אם נפתח","נקודת ציון, מקום מפגש של האינטלקטואלים. מופיע גם באינסטגרם של נדב בורנשטיין",G),
("SiL - coffee breakfast & more","cafes","Wien",N,N,"בוקר-צהריים","","ליד חנות הדיסקים",G),
("Demel","cafes","Kohlmarkt 14, 1010 Wien",48.2087,16.3672,"כל יום, בערך 9:00-19:00","","בית קפה מפורסם עם תור מטורף. אפשר לעצור בעמדת Take Away ולקחת רק קייזרשמרן, שוקו וקפה. השוקו והקייזר מושלמים, הקפה חביב (מהפוסט בפייסבוק)",G),
("Öfferl - Wollzeile 31","cafes","Wollzeile 31, 1010 Wien",48.2085,16.3780,"בוקר-ערב","","מאפייה וביסטרו (יש עוד סניפים, רק חלק הם גם ביסטרו)",G),
("ERICH","cafes","1070 Wien (ליד St.-Ulrichs-Platz)",48.2032,16.3543,"","","קפה ואוכל קליל מומלץ",G),
("Gerstner K. u. K. Hofzuckerbäcker","cafes","Kärntner Straße 51, 1010 Wien",48.2031,16.3696,"כל יום, בערך 10:00-23:00","הבניין מקושט מאוד בחג. לא הצליחו להזמין מקום, כדאי לנסות (באזור 17:00)","קונדיטוריה, בוקר וביסטרו, עיצוב מלכותי מדהים. הקפה והקייזרשמרן מעולים. מופיע גם ב-TikTok",G),
("Adlerhof","cafes","Burggasse 51, 1070 Wien",48.2042,16.3502,"א'-ה' 8:00-24:00, ו'-ש' עד 2:00","","ארוחות בוקר ובראנץ' נחמדים, עיצוב משגע, לא זולה. קפה, ביסטרו ובר",FB),
("Klyo","cafes","Uraniastraße 1, 1010 Wien (על תעלת הדנובה)",48.2117,16.3843,"בוקר-צהריים","","ארוחות בוקר וצהריים, בית קפה מעוצב על הדנובה. יפה וטעים, מרוחק מהעיר",FB),
("Palmenhaus","cafes","Burggarten 1, 1010 Wien",48.2052,16.3664,"בוקר-ערב","","בית קפה מעוצב בחממה, מקום מדהים! האוכל סביר, מאוד עמוס. מומלץ ביום בהיר ושמשי, עדיף לקראת שקיעה",FB),
("Café Landtmann","cafes","Universitätsring 4, 1010 Wien",48.2117,16.3612,"כל יום 7:30-24:00","","בית קפה וינאי קלאסי (מ-TikTok)",TT),
("Café im Kunsthistorischen Museum","cafes","Maria-Theresien-Platz, 1010 Wien (בתוך המוזיאון)",48.2038,16.3617,"לפי שעות המוזיאון","","בית קפה מרהיב מתחת לכיפה של המוזיאון לתולדות האמנות (מ-TikTok)",TT),
# ---------- museums ----------
("רובע המוזיאונים (MuseumsQuartier)","museums","Museumsplatz 1, 1070 Wien",48.2035,16.3584,"המתחם פתוח תמיד, לכל מוזיאון שעות משלו","בחורף יש בחצר כפר חורף עם דוכנים","",G),
("Palais des Beaux Arts","museums","Löwengasse 47, 1030 Wien",48.2079,16.3926,"","","עבודות אמנות מתקופות שונות בבניין מהמם. קרוב לבית הונדרטוואסר",G),
("בית המוזיקה (Haus der Musik)","museums","Seilerstätte 30, 1010 Wien",48.2038,16.3737,"כל יום 10:00-22:00","","",G),
("המוזיאון לאומנות שימושית (MAK)","museums","Stubenring 5, 1010 Wien",48.2077,16.3815,"ג' 10:00-21:00, ד'-א' 10:00-18:00, ב' סגור","","מומלץ",G),
("מוזיאון סיסי (Sisi Museum, הופבורג)","museums","Michaelerkuppel, 1010 Wien",48.2077,16.3660,"כל יום 9:00-17:30 בערך","","20 יורו, היה תור ארוך וויתרנו (מהפוסט בפייסבוק)",FB),
("אלברטינה (Albertina)","museums","Albertinaplatz 1, 1010 Wien",48.2045,16.3681,"כל יום 10:00-18:00, ד' ו-ו' עד 21:00","","",FB),
("מאדאם טוסו","museums","Riesenradplatz 1, 1020 Wien (בפראטר)",48.2165,16.3955,"כל יום, בערך 10:00-18:00","","מוזיאון השעווה",FB),
("מוזיאון השוקולד (Chocolate Museum Vienna)","museums","Wien (בפראטר)",N,N,"","","סדנת שוקולד כיפית עם ילדים",FB),
("אוצר הקיסרות (Schatzkammer)","museums","Hofburg, Schweizerhof, 1010 Wien",48.2066,16.3655,"ד'-ב' 9:00-17:30, ג' סגור","","מ-TikTok",TT),
# ---------- shops ----------
("Shop Haas & Haas","shops","Stephansplatz 4, 1010 Wien",48.2087,16.3730,"ב'-ש'","","חנות תה",G),
("CONTINIS","shops","Wien",N,N,"","","סוחר תקליטים. עתיקות ויד שנייה במצב מעולה",G),
("Fabienne Chocolaterie","shops","Wien",N,N,"","","פרלינים בעבודת יד",G),
("CHANEL","shops","1010 Wien (אזור Kohlmarkt / Goldenes Quartier)",N,N,"ב'-ש'","","",G),
("Saint Laurent","shops","1010 Wien (Goldenes Quartier)",N,N,"ב'-ש'","","",G),
("TK Maxx","shops","Wien",N,N,"ב'-ש'","","",G),
("FJO","shops","Wien",N,N,"","","חנות מומלצת יד 2",G),
("HABARI Design Store","shops","Wien",N,N,"","","חנות עיצוב וכלי בית",G),
("Miu Miu Wien","shops","1010 Wien (Goldenes Quartier)",N,N,"ב'-ש'","","Deck shoes",G),
("Longchamp","shops","1010 Wien",N,N,"ב'-ש'","","",G),
("Timberland Retail Wien","shops","Wien",N,N,"ב'-ש'","","",G),
("Lindt Chocolate Boutique","shops","Wien",N,N,"ב'-ש'","","מ-TikTok",TT),
("רחוב מריה הילפר (Mariahilfer Straße)","shops","Mariahilfer Straße, 1060/1070 Wien",48.1985,16.3500,"ב'-ש'","","כל הרשתות",FB),
("רחוב קרנטנר (Kärntner Straße)","shops","Kärntner Straße, 1010 Wien",48.2050,16.3707,"ב'-ש'","מקושט מאוד בחג, עדיף להגיע לקראת השקיעה ובערב","רשתות וגם מותגי יוקרה. בפינה פפיון ענק של אורות",FB),
("קניון SCS","shops","Vösendorf (מחוץ לעיר)",N,N,"ב'-ש'","","מרוחק מהעיר, יש פריימרק. לדעתה לא שווה",FB),
# ---------- christmas ----------
("שוק חג המולד בכיכר העירייה (Rathausplatz)","christmas","Rathausplatz, 1010 Wien",48.2108,16.3575,"כל יום 10:00-22:00, וביום 24.12 עד 18:30","פתוח עד 26.12","השוק הכי מפורסם: בית העירייה ברקע, עץ ענק, פארק מלא אורות ומתחם החלקה. לטעום: גלוויין/פונץ', ערמונים קלויים, קזה-קריינר. מהפוסט: הלב בכניסה, גלגל ענק ומתקנים. פרצל ענק היה יבש, עדיף לקנות רק מה שמכינים במקום",FB),
("שוק חג המולד במריה תרזה (Maria-Theresien-Platz)","christmas","Maria-Theresien-Platz, 1010 Wien",48.2040,16.3610,"בערך 11:00-21:00","בדרך כלל פתוח עד 26.12. לבדוק תאריכים","בין שני המוזיאונים",FB),
("שוק חג המולד בארמון שנברון","christmas","Schloss Schönbrunn, 1130 Wien",48.1849,16.3122,"עד 23.12: 10:00-21:00. ביום 24.12: 10:00-16:00. 25.12-6.1: 10:00-19:00","פתוח עד 6.1.2027, אז מתאים גם ל-27-30","שוק גדול מול הארמון המואר, כוכב ענק בכניסה. קרוסלה, גלגל ענק, החלקה. חדש: Sternensalon, מתחם מקורה ומחומם עם מרפסת פנורמית. כדאי לטייל קודם בארמון ובגנים ולהגיע לקראת החשכה",FB),
("שוק חג המולד בארמון בלוודר","christmas","Prinz-Eugen-Straße 27, 1030 Wien",48.1915,16.3809,"עד 23.12: א'-ו' 11:00-21:00, סופ\"ש 10:00-21:00. 24-31.12: 11:00-17:00","פתוח עד 31.12, אז מתאים גם ל-27-30 (עד 17:00)","שוק קטן ויפה מול בלוודר העליון, הארמון משתקף במים. מושלם לשקיעה ולצילום, אפשר לשלב עם אוסף האמנות",FB),
("שוק חג המולד בסטפנספלאץ","christmas","Stephansplatz, 1010 Wien",48.2085,16.3728,"כל יום 11:00-21:00, ביום 24.12 עד 16:00, בימים 25-26.12 עד 19:00","פתוח עד 26.12","למרגלות הקתדרלה המוארת: קישוטים, מאכלים אוסטריים ושתייה חמה. להמשיך ברגל לגראבן ולקרנטנר שטראסה. מהפוסט: לביבת ענק עם טופינגס מעולה, הסופגניה הייתה סתמית",FB),
("שוק Am Hof","christmas","Am Hof, 1010 Wien",48.2112,16.3676,"ב'-ה' 11:00-21:00, ו'-א' 10:00-21:00. אוכל ושתייה עד 22:00","פתוח עד 23.12","אמנות, עבודות יד ומתנות בכיכר היסטורית. סיבוב מומלץ: פרייונג, אם הוף, גראבן, סטפנספלאץ. מהפוסט: מלא אוכל, הכי טעימות הלחמניות בריוש עם רוטב וניל. לחפש את דוכן הרקלט. להביא מזומן, לא בכל מקום מקבלים אשראי",FB),
("שוק ספיטלברג (Spittelberg)","christmas","Spittelberggasse, 1070 Wien",48.2027,16.3540,"א'-ו' 14:00-21:30, סופ\"ש וחגים 11:00-21:30","פתוח עד 23.12","סמטאות עתיקות ברובע 7, גלריות וברים. הכי שמח בערב. עמוס מאוד בסופ\"ש: להגיע מוקדם או באמצע השבוע. צמוד לרובע המוזיאונים",FB),
("שוק האוניברסיטה (Altes AKH)","christmas","Spitalgasse 2, 1090 Wien",48.2160,16.3540,"","בדרך כלל נסגר ב-23.12","",FB),
("שוק קארל פלאץ (Karlsplatz)","christmas","Karlsplatz, 1040 Wien",48.1985,16.3717,"אמנות 12:00-20:00, אוכל ושתייה עד 21:00","פתוח עד 23.12","שוק האמנים: עבודות יד מקוריות, אוכל אורגני (מרקים, מאפים). טוב למתנה אחרת. מול כנסיית קרל",FB),
("Altwiener Christkindlmarkt (Freyung)","christmas","Freyung, 1010 Wien",48.2112,16.3647,"כל יום 10:00-21:00","פתוח עד 23.12","אחד הוותיקים (מסורת מ-1772): עבודות יד, קרמיקה ומאכלים מסורתיים. אווירת וינה הישנה. לשלב עם אם הוף",TT),
("רחוב גרבן (Graben)","christmas","Graben, 1010 Wien",48.2087,16.3697,"תמיד","אורות חג. עדיף לקראת השקיעה ובערב","רחוב מקושט",FB),
("רחוב קולמרקט (Kohlmarkt)","christmas","Kohlmarkt, 1010 Wien",48.2090,16.3675,"תמיד","אורות חג. עדיף לקראת השקיעה ובערב","רחוב מקושט, מותגי יוקרה",FB),
("Sluka","christmas","Rathausplatz 8, 1010 Wien",48.2101,16.3580,"","","קונדיטוריה מקושטת (בפוסט כתוב ברחוב Kärntner, לבדוק את הסניף)",FB),
# ---------- misc ----------
("פראטר (Prater)","misc","Prater, 1020 Wien (תחנת Praterstern)",48.2166,16.3958,"הגלגל הענק פתוח כל השנה, חלק מהמתקנים סגורים בחורף","","יש מסעדות ובתי קפה, פארק מהמם. תחנת Praterstern צמודה (תחתית). לונה פארק ענק, משלמים לפי שימוש",G),
("בית הונדרטוואסר","misc","Kegelgasse 34-38, 1030 Wien",48.2072,16.3944,"מבחוץ תמיד. מרכז המבקרים בערך 9:00-18:00","","יש מרכז מבקרים ומוזיאון שווה. המלצה של תום",G),
("Burggarten","misc","Burggarten, 1010 Wien",48.2047,16.3665,"בשעות היום","","מומלץ. ליד מוזיאונים ובית האופרה. פארק ארמון הופבורג: מאוד יפה, מתאים יותר לאביב/קיץ",G),
("בית הפרפרים (Schmetterlinghaus)","misc","Burggarten, 1010 Wien",48.2052,16.3664,"כל יום, בערך 10:00-16:00 בחורף","","חמוד מאוד, 10 יורו, סיבוב של חצי שעה בערך",FB),
("נאשמרקט (Naschmarkt)","misc","Naschmarkt, 1060 Wien",48.1985,16.3625,"ב'-ש', סגור ביום א'","","נחמד ולא יותר",FB),
("קתדרלת סנט סטפן","misc","Stephansplatz 3, 1010 Wien",48.2084,16.3731,"כל יום","בחג יש מיסות, הכניסה לתיירים מוגבלת","בעיקר בערב ולשוק",FB),
("בית האופרה הממלכתי","misc","Opernring 2, 1010 Wien",48.2030,16.3690,"","כדאי לבדוק הופעות בתאריכי הטיול","מ-TikTok",TT),
("גן החיות שנברון","misc","Maxingstraße 13b, 1130 Wien",48.1823,16.3029,"כל יום, בערך 9:00-16:30 בחורף","פתוח גם בחגים","מ-TikTok",TT),
# ---------- from Instagram (Nadav Bornstein + MAST) ----------
("PARÉMI Boulangerie – Pâtisserie","cafes","1010 Wien",N,N,"בוקר-אחה\"צ","","\"ממלכה של מאפים עם קרואסון\" (מאינסטגרם, נדב בורנשטיין)",IG),
("Figlmüller","restaurants","Wollzeile 5, 1010 Wien",48.2090,16.3745,"כל יום, צהריים-ערב","חשוב להזמין מקום","שניצל ענק מפורסם (מאינסטגרם, נדב בורנשטיין)",IG),
("Mochi","restaurants","Praterstraße 15, 1020 Wien",48.2140,16.3815,"צהריים-ערב","כדאי להזמין מקום","מסעדה יפנית מוכרת (מאינסטגרם, נדב בורנשטיין)",IG),
("MAST Weinbistro","restaurants","Porzellangasse 53, 1090 Wien",48.2225,16.3610,"ערב","","ביסטרו יין עם מנות עונתיות (מאינסטגרם של המסעדה)",IG),
("הספרייה הלאומית (Prunksaal)","museums","Josefsplatz 1, 1010 Wien",48.2063,16.3670,"כל יום 10:00-18:00, ה' עד 21:00","","האולם המפואר של הספרייה (מאינסטגרם, נדב בורנשטיין)",IG),
("Hotel Kaiserin Elisabeth","misc","Weihburggasse 3, 1010 Wien",48.2069,16.3725,"","","מלון היסטורי ליד סטפנספלאץ (מאינסטגרם, נדב בורנשטיין)",IG),
# ---------- bars (Sivan, typed in chat) ----------
("R&Bar","bars","Wien",N,N,"ערב","","",U),
("Josef Tiki Bar","bars","Wien",N,N,"ערב","","בר טיקי",U),
# ================= SUGGESTIONS (source = "suggestion", not Sivan's picks) =================
("Kaffemik","cafes","Zollergasse 5, 1070 Wien",48.2005,16.3510,"בוקר-אחה\"צ","","קפה ספשלטי קטן ואהוב",S),
("Jonas Reindl","cafes","Währinger Straße 2-4, 1090 Wien",48.2157,16.3605,"בוקר-אחה\"צ","","קפה ספשלטי ליד שוטנטור",S),
("Balthasar Kaffee Bar","cafes","Praterstraße 38, 1020 Wien",48.2160,16.3860,"בוקר-אחה\"צ","","קפה ספשלטי ועוגות, בדרך לפראטר",S),
("Café Phil","cafes","Gumpendorfer Straße 10-12, 1060 Wien",48.2000,16.3600,"בוקר-ערב","","בית קפה עם ספרים ורהיטי וינטג' שאפשר לקנות",S),
("Café Sperl","cafes","Gumpendorfer Straße 11, 1060 Wien",48.2000,16.3595,"בוקר-ערב","","בית קפה וינאי קלאסי, פחות תיירותי מסנטרל",S),
("Café Prückel","cafes","Stubenring 24, 1010 Wien",48.2072,16.3790,"בוקר-ערב","","בית קפה וינאי משנות ה-50, ליד ה-MAK",S),
("Joseph Brot","cafes","Landstraßer Hauptstraße 4, 1030 Wien",48.2060,16.3850,"בוקר-ערב","","מאפייה וביסטרו, לחמים ומאפים מעולים",S),
("Figar","cafes","Kirchengasse 18, 1070 Wien",48.2010,16.3530,"בוקר-ערב","","ארוחות בוקר טובות בנויבאו",S),
("Plachutta Wollzeile","restaurants","Wollzeile 38, 1010 Wien",48.2080,16.3790,"כל יום, צהריים-ערב","להזמין מקום","טאפלשפיץ, המנה הווינאית הקלאסית",S),
("Glacis Beisl","restaurants","Breite Gasse 4, 1070 Wien",48.2040,16.3560,"צהריים-ערב","","אוכל וינאי עם חצר, צמוד לרובע המוזיאונים",S),
("Gasthaus Pöschl","restaurants","Weihburggasse 17, 1010 Wien",48.2060,16.3740,"צהריים-ערב","","בייזל וינאי קטן ואהוב",S),
("Zum Schwarzen Kameel","restaurants","Bognergasse 5, 1010 Wien",48.2100,16.3685,"ב'-ש'","","מעדניה ובר כריכים קטנים היסטורי, גם מסעדה",S),
("NENI am Naschmarkt","restaurants","Naschmarkt 510, 1060 Wien",48.1985,16.3620,"ב'-ש'","","מסעדה ישראלית-ים תיכונית של חיה מולכו",S),
("Pizza Mari'","restaurants","Leopoldsgasse 23a, 1020 Wien",48.2175,16.3760,"צהריים-ערב","","פיצה נפוליטנית מעולה",S),
("Skopik & Lohn","restaurants","Leopoldsgasse 17, 1020 Wien",48.2170,16.3760,"ערב","","ביסטרו עם תקרה מצוירת מפורסמת, אוכל וינאי מודרני",S),
("Loos American Bar","bars","Kärntner Durchgang 10, 1010 Wien",48.2070,16.3710,"ערב-לילה","","בר קוקטיילים קטנטן ואייקוני של אדולף לוס",S),
("Krypt","bars","Berggasse 7, 1090 Wien",48.2160,16.3630,"ערב-לילה","","בר קוקטיילים במרתף",S),
("Kleinod","bars","Singerstraße 7, 1010 Wien",48.2075,16.3725,"ערב-לילה","","בר קוקטיילים מעוצב ליד סטפנספלאץ",S),
("Das Dachboden","bars","Lerchenfelder Straße 1-3, 1070 Wien (מלון 25hours)",48.2060,16.3540,"אחה\"צ-לילה","","בר על הגג עם נוף לעיר",S),
("Leopold Museum","museums","Museumsplatz 1, 1070 Wien",48.2030,16.3590,"כל יום 10:00-18:00 (בחורף ג' סגור)","","שילה וקלימט, ברובע המוזיאונים",S),
("ארמון בלוודר העליון","museums","Prinz-Eugen-Straße 27, 1030 Wien",48.1915,16.3809,"כל יום 9:00-18:00","","\"הנשיקה\" של קלימט. אפשר לשלב עם השוק בחצר",S),
("המוזיאון לתולדות האמנות (Kunsthistorisches Museum)","museums","Maria-Theresien-Platz, 1010 Wien",48.2038,16.3617,"ג'-א' 10:00-18:00, ה' עד 21:00","","אחד המוזיאונים הגדולים באירופה. בית הקפה שלו כבר ברשימה",S),
("הסצסיון (Secession)","museums","Friedrichstraße 12, 1010 Wien",48.2005,16.3655,"ג'-א' 10:00-18:00","","פריז בטהובן של קלימט, ליד הנאשמרקט",S),
("Manner Shop","shops","Stephansplatz 7, 1010 Wien",48.2083,16.3718,"כל יום","","הוופלים הוורודים, מתנה קלאסית",S),
("Xocolat","shops","Freyung 2, 1010 Wien (Palais Ferstel)",48.2110,16.3655,"ב'-ש'","","שוקולד בעבודת יד בפסאז' יפה",S),
("Dorotheum","shops","Dorotheergasse 17, 1010 Wien",48.2070,16.3690,"ב'-ש'","","בית מכירות פומביות היסטורי, אפשר להסתובב ולראות עתיקות",S),
("Augarten Porzellan","shops","Spiegelgasse 3, 1010 Wien",48.2075,16.3700,"ב'-ש'","","פורצלן וינאי, מתנות יפות",S),
("Feine Dinge","shops","Margaretenstraße 35, 1040 Wien",48.1950,16.3600,"ב'-ש'","","קרמיקה ועיצוב לבית",S),
("Steffl Kaufhaus","shops","Kärntner Straße 19, 1010 Wien",48.2060,16.3710,"ב'-ש'","","הכלבו הכי קרוב לסלפרידג׳ס/בון מרשה בווינה: 7 קומות של מותגי מעצבים, קוסמטיקה ואופנה, ובגג Sky Bar עם נוף. (בווינה אין כלבו בסדר הגודל של לאפייט)",S),
("48er-Tandler","shops","Siebertgasse 21, 1050 Wien",48.1830,16.3420,"שלישי-שישי בערך 9:00-18:00, שבת עד 15:00","בימים שלכם: פתוח 22-23 ו-28-30. סגור ביום ראשון 27.12","חנות יד שנייה של עיריית וינה: כלי בית, רהיטים, ספרים ובגדים במחירים זולים מאוד. מקומיים לגמרי, לא תיירותי. סגור בימי שני",S),
("Carla Mittersteig (Caritas)","shops","Mittersteig 10, 1040 Wien",48.1940,16.3600,"שני-שבת","בימים שלכם: פתוח 21-23 ו-28-30. סגור ביום ראשון 27.12","חנות יד שנייה גדולה של קאריטס: בגדים, כלי בית ורהיטים",S),
("Burggasse 24","shops","Burggasse 24, 1070 Wien",48.2040,16.3550,"שני-שבת","בימים שלכם: פתוח 21-23 ו-28-30. סגור ביום ראשון 27.12","חנות וינטג' לבגדים עם בית קפה, באזור של Ulrich ו-Erich",S),
("Polyklamott","shops","Hofmühlgasse 6, 1060 Wien",48.1950,16.3530,"שני-שבת","בימים שלכם: פתוח 21-23 ו-28-30. סגור ביום ראשון 27.12","בגדי יד שנייה, קרוב למריה הילפר",S),
("Flo Vintage Mode","shops","Schleifmühlgasse 15a, 1040 Wien",48.1965,16.3640,"שני-שבת","בימים שלכם: פתוח 21-23 ו-28-30. סגור ביום ראשון 27.12","וינטג' איכותי ויוקרתי (שנות ה-20 עד ה-80), ליד הנאשמרקט",S),
("Lichterloh","shops","Gumpendorfer Straße 15-17, 1060 Wien",48.1995,16.3590,"שני-שבת","בימים שלכם: פתוח 21-23 ו-28-30. סגור ביום ראשון 27.12","עיצוב ורהיטים וינטג' מאמצע המאה, יותר לראות מלקנות",S),
("פשפשוק הנאשמרקט (Flohmarkt)","shops","Kettenbrückengasse, 1050 Wien",48.1965,16.3590,"רק בשבת, בערך 6:30-14:00","השבת היחידה בטיול היא 26.12, כשאתם בהרים. כנראה לא יתאים","שוק הפשפשים הגדול והמקומי של וינה",S),
# ---------- added 2026-11-24 ----------
("Scotch & Soda","shops","Wien",N,N,"ב'-ש'","","לבדוק לפני שהולכים שהסניף עדיין פתוח",U),
("L'Occitane en Provence","shops","Wien (כמה סניפים במרכז)",N,N,"ב'-ש'","","הקישור מחפש את הסניפים בווינה",U),
("Goldenes Quartier","shops","Tuchlauben / Am Hof, 1010 Wien",48.2108,16.3681,"ב'-ש'","","רובע בוטיקים של בתי אופנה (Louis Vuitton, Prada, Miu Miu, Saint Laurent ועוד). לא כלבו, אבל החוויה הכי קרובה לגאלרי לאפייט/בון מרשה",S),
# ---------- added 2026-12-07 ----------
("Duft und Kultur","shops","Tuchlauben 17, 1010 Wien",48.2101,16.3698,"ב'-ש' (לבדוק שעות לפני)","","בשמים ומוצרי ניחוח של בתי בושם קטנים. מקום טוב למתנות לחג (מהאינסטגרם של ninwien)",IG),
("the crumble","cafes","Schlösselgasse 18, 1080 Wien",48.2127,16.3527,"ד'-א' 10:00-18:00","בימים שלכם: פתוח 23.12, 27.12 ו-30.12. סגור בימי שני ושלישי","קראמבלים, מומלץ. בר קינוחים וקפה ברובע ה-8",G),
("Brioche und Brösel","restaurants","Rotenturmstraße 11, 1010 Wien",48.2097,16.3746,"כל יום (לבדוק שעות לפני)","","זול, בערך 25 יורו לזוג. המבורגר שניצל של פיגלמילר בלי ישיבה רשמית: ריבת בצל, מיונז פטרוזיליה ולימון כבוש",IG),
("Cucina Itameshi","restaurants","Praterstraße 70, 1020 Wien",48.2168,16.3918,"ב'-ש' 12:00-23:00","בימים שלכם: פתוח 21-23 ו-28-30, סגור ביום ראשון 27.12. צריך להזמין מקום מראש","הכי בא לי לנסות! שילוב יצירתי של יפני ואיטלקי, מחיר בינוני (בערך 70 יורו לזוג). צריך להזמין מראש",IG),
("Zum Weißen Rauchfangkehrer","restaurants","Weihburggasse 4, 1010 Wien",48.2064,16.3727,"כל יום 12:00-21:45","לבדוק שעות בחג","רשות. אוכל אוסטרי קלאסי בבית היסטורי עם פסנתרן בלייב, מופיע במדריך מישלן. יקר יותר (בערך 130 יורו לזוג). המנה של הבית: שניצל וינאי",IG),
("חורף ברובע המוזיאונים (Winter im MQ)","christmas","Museumsplatz 1, 1070 Wien",48.2035,16.3585,"א'-ו' 16:00-23:00, סופ\"ש וחגים 14:00-23:00","פתוח עד 23.12","פחות שוק, יותר בילוי ערב: פונץ', מוזיקה ודי-ג'ייז. צמוד לשפיטלברג",U),
("שוק פארק טורקנשנץ (Türkenschanzpark)","christmas","Türkenschanzpark, 1180 Wien",48.2353,16.3307,"א'-ו' מ-15:00, סופ\"ש מ-12:00. עבודות יד עד 21:00, אוכל עד 22:00","פתוח עד 23.12","מקומי. שוק רומנטי עם הרבה פחות תיירים, ברובע 18. עם שלג נראה כמו נרניה",U),
]

out = []
# מקומות שהוסרו: נשארים ב-P כדי שהמספור לא ישתנה, אבל לא נכנסים לרשימה. האפליקציה מוחקת אותם גם מטלפונים שכבר הותקנו
REMOVED = {"קניון SCS"}
# איך מגיעים (תחבורה ציבורית)
STATION = {
    "שוק חג המולד בארמון שנברון": "U4 – Schönbrunn",
    "שוק חג המולד בארמון בלוודר": "חשמלית D – Schloss Belvedere",
    "שוק חג המולד בכיכר העירייה (Rathausplatz)": "U2 – Rathaus",
    "שוק חג המולד בסטפנספלאץ": "U1/U3 – Stephansplatz",
    "Altwiener Christkindlmarkt (Freyung)": "U3 – Herrengasse",
    "שוק Am Hof": "U3 – Herrengasse",
    "שוק ספיטלברג (Spittelberg)": "U3 – Volkstheater",
    "חורף ברובע המוזיאונים (Winter im MQ)": "U2/U3 – Volkstheater",
    "שוק קארל פלאץ (Karlsplatz)": "U1/U4 – Karlsplatz",
    "שוק פארק טורקנשנץ (Türkenschanzpark)": "אוטובוס 10A/37A/40A – Dänenstraße",
}
# מקומות שהתוכן שלהם עודכן: מעלים את המספר כדי שהעדכון יגיע גם לטלפונים שכבר מותקנים (מחליף שעות/הערות/הגעה, שומר ביקרנו ומועדף)
REV = {n: 1 for n in STATION}
# הערה כללית בראש לשונית בקטגוריה
TIPS = {"christmas": "שימו לב: רוב השווקים נסגרים ב-23.12. אחרי החג נשארים רק שנברון (עד 6.1), בלוודר (עד 31.12), ורטהאוס וסטפנספלאץ (עד 26.12). ב-24.12 כולם נסגרים מוקדם.\nטיפ: לא לנסות להספיק הכול. פרייונג + אם הוף + סטפנספלאץ הם סיבוב אחד בהליכה, וכך גם שפיטלברג + רובע המוזיאונים."}
# מועדפים מראש (לב ♥)
FAV = {"Cucina Itameshi"}
removed_ids = []
for i, (name, cat, addr, lat, lng, hours, xmas, note, src) in enumerate(P, 1):
    if name in REMOVED:
        removed_ids.append(i); continue
    q = name.split(" (")[0] if not name.isascii() else name
    # use the Latin name inside parentheses when the name is Hebrew
    if "(" in name and not name.split("(")[0].isascii():
        q = name.split("(")[1].rstrip(")")
    out.append({
        "id": i, "name": name, "category": cat, "address": addr,
        "lat": lat, "lng": lng, "hours": hours, "christmas_note": xmas,
        "note": note, "source": src,
        "gmaps_url": "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(q + " Wien"),
        "visited": False,
        "suggested": src == S,
        **({"favorite": True} if name in FAV else {}),
        **({"station": STATION[name]} if name in STATION else {}),
        **({"rev": REV[name]} if name in REV else {}),
    })

# רשימת קניות התחלתית (נכנסת פעם אחת לכל טלפון; id קבוע, לא לשנות). פריט חדש = id חדש
SHOPPING = [
    {"id": "s1", "text": "תיק לונגשאמפ קטן או בינוני", "note": "Longchamp Le Pliage", "link": "https://www.longchamp.com/gb/en/le-pliage/005/le-pliage-by-size/005tai/le-pliage-s/005tai00s/"},
    {"id": "s2", "text": "שמן לשיער Absolut Repair", "note": "L'Oréal Professionnel"},
    {"id": "s3", "text": "סבון פצעונים", "note": "La Roche-Posay Effaclar", "link": "https://www.larocheposay.gr/effaclar/effaclar-micro-peeling-purifying-gel-katharismou-proswpou"},
    {"id": "s4", "text": "סרום מקדם הגנה 50", "note": "Kiehl's, מיתוג צהוב"},
    {"id": "s5", "text": "מתיר קשרים", "note": "L'Occitane", "link": "https://gr.loccitane.com/products/aromachologie-volume-strength-leave-in-detangling-mist?variant=55368089469311"},
    {"id": "s6", "text": "תכשיר לפני חפיפה", "note": "L'Occitane", "link": "https://at.loccitane.com/products/mizellen-pre-shampoo"},
    {"id": "s7", "text": "נעלי Dropset 4", "note": "Adidas, מידה 37⅓", "link": "https://www.adidas.de/en/search?q=Dropset+4+power"},
    {"id": "s8", "text": "יוניקלו: חזיות, פיג׳מה ארוכה, חליפות פנאי", "note": "חוץ ממה שתכננתי"},
    {"id": "s9", "text": "קרם גוף", "note": "Aesop / Loewe"},
    {"id": "s10", "text": "נעלי סירה Miu Miu?", "note": "Miu Miu", "link": "https://www.farfetch.com/uk/shopping/women/miu-miu-bleached-leather-deck-shoes-item-36059008.aspx"},
    {"id": "s11", "text": "מייק אפ שרלוט / שאנל", "note": "ליסה", "done": True},
    {"id": "s12", "text": "חולצות אלגנטיות!"},
    {"id": "s13", "text": "גומיות יפות לשיער + מטפחות"},
    {"id": "s14", "text": "קרם הגנה כתום", "note": "Purito"},
    {"id": "s15", "text": "תיק גב נאה"},
    {"id": "s16", "text": "חגורה", "note": "Bottega Veneta"},
    {"id": "s17", "text": "נעלי בלרינה שחורות", "note": "H&M"},
    {"id": "s18", "text": "קרם BB", "note": "Erborian"},
]

B = "https://www.zillergrund.at/de/"
SPA = B + "wellnesshotel-zillertal/best-spa-uebersicht.html"
SKI = B + "aktivurlaub/skihotel-zillertal.html"
FOOD = B + "kulinarik/gourmetpension-plus.html"
HOTEL = {
    "name": "ZillergrundRock",
    "url": B + "index.html",
    "note": "24 עד 26 בדצמבר, מאירהופן, צילרטל. השעות והמחירים מאתר המלון, כדאי לוודא בקבלה (8:00-22:00)",
    "items": [
        {"id": "h-sky", "group": "ספא ובריכות", "text": "בריכת אינפיניטי בחוץ על הגג (Sky Pool)", "note": "20 מטר, מים 32-34°, נוף להרים. 8:00-20:00", "link": SPA},
        {"id": "h-skysauna", "group": "ספא ובריכות", "text": "סאונת פנורמה ב-Sky Spa + מרפסת התצפית Cloud7", "note": "סאונה 10:30-19:30", "link": SPA},
        {"id": "h-zillerpool", "group": "ספא ובריכות", "text": "בריכה מקורה עם מי מעיין (Zillerpool)", "note": "7:30-22:00", "link": SPA},
        {"id": "h-nature", "group": "ספא ובריכות", "text": "Nature Garden Spa: חמש סאונות וחדרי אדים", "note": "מגיל 16, בלי בגדי ים. סאונות 13:00-19:30, ובמזג אוויר רע מ-12:00", "link": SPA},
        {"id": "h-waterbed", "group": "ספא ובריכות", "text": "טרקלין מיטות מים מעץ צירבה + בריכה טבעית בגינה", "link": SPA},
        {"id": "h-kneipp", "group": "ספא ובריכות", "text": "מסלול קנייפ (מים חמים וקרים לרגליים)", "link": SPA},
        {"id": "h-spanight", "group": "ספא ובריכות", "text": "ספא נייט: ביום שלישי הספא פתוח עד 22:00", "note": "לא יוצא בימים שלכם (24-26 הם חמישי-שבת), אלא אם המלון משנה בחג", "link": SPA},
        {"id": "h-massage", "group": "ספא ובריכות", "text": "עיסוי", "note": "25 דק' מ-44€, 50 דק' מ-89€. כדאי להזמין מראש", "link": SPA},
        {"id": "h-robe", "group": "ספא ובריכות", "text": "חלוק מחכה בחדר. כפכפים 7€, אפשר להביא מהבית", "link": SPA},
        {"id": "h-snowshoe", "group": "פעילויות בחורף", "text": "הליכה מודרכת בנעלי שלג", "note": "חלק מתוכנית הפעילויות החינמית של המלון", "link": SKI},
        {"id": "h-program", "group": "פעילויות בחורף", "text": "תוכנית פעילויות חינמית: יוגה, טיולים מודרכים וטיפים מקומיים", "note": "לבדוק בקבלה מה יש בימים שלכם", "link": B + "index.html"},
        {"id": "h-yoga", "group": "פעילויות בחורף", "text": "חדר יוגה וכושר עם נוף (Sky Spa)", "note": "חדר כושר 8:00-20:00, חינם", "link": SPA},
        {"id": "h-shuttle", "group": "פעילויות בחורף", "text": "שאטל חינם למאירהופן ולסקי", "note": "מהמלון מ-8:15 כל חצי שעה עד 11:00. חזרה מ-Spar מאירהופן מ-14:10", "link": SKI},
        {"id": "h-winter", "group": "פעילויות בחורף", "text": "בסביבה: מגלשת מזחלות, החלקה על הקרח, טיולי חורף ושמורת Zillergrund", "link": SKI},
        {"id": "h-breakfast", "group": "אוכל ושתייה", "text": "ארוחת בוקר", "note": "7:30-10:30", "link": FOOD},
        {"id": "h-lunch", "group": "אוכל ושתייה", "text": "ארוחת צהריים קלה + עוגות מהקונדיטוריה של המלון", "note": "חם 14:00-16:00, קר עד 16:30. כלול במחיר", "link": FOOD},
        {"id": "h-dinner", "group": "אוכל ושתייה", "text": "ארוחת ערב של 6 מנות", "note": "מתיישבים בין 18:00 ל-20:00. כלול במחיר", "link": FOOD},
        {"id": "h-juice", "group": "אוכל ושתייה", "text": "בר מיצים ושתייה קלה חינם עד 17:00", "note": "שאר המשקאות בתשלום", "link": FOOD},
        {"id": "h-rocky7", "group": "אוכל ושתייה", "text": "מסעדת השף RockySeven (3 כובעי גו-מיו)", "note": "13 מנות בימי שישי ב-18:00, 120€ לאורחים. להזמין עד חמישי 12:00. אם פתוח בחג, זה יוצא ב-25.12", "link": B + "kulinarik/restaurant-rocky7.html"},
        {"id": "h-bar", "group": "אוכל ושתייה", "text": "Frieda's Bar: קוקטיילים ויין, מוזיקה חיה פעם בשבוע", "link": FOOD},
        {"id": "h-wine", "group": "אוכל ושתייה", "text": "טעימת יין שבועית עם בעל המלון (Kleine Weinreise)", "link": FOOD},
    ],
}

# ---------- daily schedule (tab "לו״ז") ----------
# The plan lives in docs/schedule.md: "## " starts a day, "- " lines are the day's items
# ("- 10:00: text" or "- ערב: text" puts the label in the time column), "חלופות" lines are the
# day's alternatives, and sections after "---" are general notes. Edit the md and rerun.
def parse_schedule(path):
    import re
    if not os.path.exists(path):
        return None
    sched = {"title": "", "intro": [], "days": [], "extra": []}
    cur = None; extra = False
    for raw in open(path, encoding="utf-8").read().splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        if line.startswith("# "):
            sched["title"] = re.sub(r"\s*\(.*?\)\s*$", "", line[2:].strip())
            continue
        if line.strip() == "---":
            extra = True; cur = None; continue
        if line.startswith("## "):
            head = line[3:].strip()
            if extra and head.startswith("שלך שעוד לא שובצו"):
                cur = None; continue  # planning to-do list, not for the app
            if extra:
                cur = {"title": head, "items": []}; sched["extra"].append(cur); continue
            m = re.search(r"(\d{1,2})(?:-(\d{1,2}))?\.12", head)
            first = int(m.group(1)) if m else None
            last = int(m.group(2)) if m and m.group(2) else first
            name, _, title = head.partition(" · ")
            cur = {"label": name.strip(), "title": title.strip(),
                   "dates": [f"2026-12-{d:02d}" for d in range(first, last + 1)] if first else [],
                   "items": [], "alts": []}
            sched["days"].append(cur); continue
        if cur is None:
            if not extra and not sched["days"]:
                sched["intro"].append(line.strip())
            continue
        t = line.strip()
        if t.startswith("- "):
            t = t[2:].strip()
            time = ""
            m = re.match(r"^([^:⭐💡\[]{1,14}):\s+(.*)$", t)
            if m and "חלופ" not in m.group(1):
                time, t = m.group(1).strip(), m.group(2).strip()
            elif re.match(r"^\d{1,2}:\d{2}:\s", t):
                time, t = t.split(": ", 1)
            cur["items"].append({"time": time, "text": t})
        elif t.startswith("(") and cur.get("items"):
            cur["items"][-1]["text"] += " " + t
        elif "alts" in cur:
            cur["alts"].append(t)
        else:
            cur["items"].append({"time": "", "text": t})
    return sched

SCHEDULE = parse_schedule(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "schedule.md"))

meta = {
    "trip": {"city": "Vienna", "weather_start": "2026-12-20", "start": "2026-12-21", "end": "2026-12-30", "away": ["2026-12-24", "2026-12-25", "2026-12-26"]},
    "categories": {"restaurants": "מסעדות", "cafes": "בתי קפה", "museums": "מוזיאונים", "shops": "חנויות", "bars": "ברים", "christmas": "חג המולד: שווקים ורחובות", "misc": "שונות ואטרקציות"},
    "places": out,
    "removed_ids": removed_ids,
    "tips": TIPS,
    "shopping": SHOPPING,
    "hotel": HOTEL,
}
if SCHEDULE:
    meta["schedule"] = SCHEDULE
# data.json goes to the repo root (served by the app); summary.md to docs/.
# Override with OUT_DIR=/some/folder to write both files somewhere else.
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = os.environ.get("OUT_DIR") or root
os.makedirs(d, exist_ok=True)
json.dump(meta, open(os.path.join(d, "data.json"), "w"), ensure_ascii=False, indent=2)

src_he = {G: "רשימה בגוגל מפות", FB: "פוסט פייסבוק", TT: "TikTok", IG: "אינסטגרם", U: "סיון", S: "הצעה"}
lines = ["# המלצות לווינה: 21-30.12.2026", "",
         f"סה\"כ {len(out)} מקומות: {sum(not p['suggested'] for p in out)} שלך ו-{sum(p['suggested'] for p in out)} הצעות שלי (מסומנות \"הצעה\", בטבלאות נפרדות בכל קטגוריה). את הדירוגים העדכניים בגוגל לא יכולתי לבדוק, אז כדאי להציץ לפני שמחליטים.", "",
         "**חשוב לגבי חג המולד:** רוב שווקי חג המולד נסגרים ב-23.12, כך שהימים 21-23 הם החלון שלכם לרובם. אחרי שתחזרו מההרים (27-30) נשארים בעיקר שנברון (הופך לשוק ראש השנה), ולפעמים גם רטהאוס, סטפנספלאץ ומריה תרזה. התאריכים מבוססים על שנים קודמות, כדאי לבדוק באתרי השווקים קרוב לנסיעה.", "",
         "**לשים לב:** לפי גוגל מפות, Café Central סגור זמנית.", ""]
for key, he in meta["categories"].items():
  for sug in (False, True):
    items = [p for p in out if p["category"] == key and p["suggested"] == sug]
    if not items: continue
    title = f"### הצעות נוספות: {he} ({len(items)})" if sug else f"## {he} ({len(items)})"
    lines += [title, "", "| שם | כתובת | שעות | הערה | מקור |", "|---|---|---|---|---|"]
    for p in items:
      if True:
        note = " ".join(x for x in [p["note"], ("🚇 " + p["station"]) if p.get("station") else "", ("🎄 " + p["christmas_note"]) if p["christmas_note"] else ""] if x)
        lines.append(f"| [{p['name'].replace('|','\\|')}]({p['gmaps_url']}) | {p['address']} | {p['hours'] or '—'} | {note or '—'} | {src_he[p['source']]} |")
    lines.append("")
open(os.path.join(d if os.environ.get("OUT_DIR") else os.path.join(root, "docs"), "summary.md"), "w").write("\n".join(lines))
print(len(out), sum(1 for p in out if p["lat"] is None))
