# Short formats: catalog cards, titles, subtitles, course pages, prices, buttons, labels, notices

Read from the academy corpus on 15/11/2026 (`corpus/`, the home page carries the full catalog of 71 cards). Every quote between guillemets is exact and `scripts/check.py` finds it in the corpus; " / " between quotes marks a line break on the page. For the long pages see `page-types.md`; for the sentence-level voice, `voice.md`.

## Contents

- 1. Catalog card blurb
- 2. Titles
- 3. Subtitles / taglines
- הזמנה לוובינר
- <title>
- <subtitle: "וובינר <עומק|מקצועי> ל<מטפלים...> ש..." or an angle>
- יום <weekday> | DD.MM.YY | בשעה 20:00 | בזום
- <logistics, pipe-separated>
- לחצו כאן ו<verb>
- 4. LMS course page description (`A/courses/<slug>`, 62 pages)
- 5. Price lines
- 6. Buttons
- 7. Home page, section labels and short member notices
- 8. Templates (fill-in patterns, each with 2 real examples)
- לחצו כאן ו{הצטרפו|הפכו|התקדמו|גלו|למדו|שדרגו} {object in club voice, plural}

Base URL `A = https://academy.tevaclub.co.il`. Counts come from scripts run over the corpus (crawl 2026-11-15).

**How the catalog was rebuilt.** The category pages were de-duplicated line by line, so most cards there look empty. The home page (`A/`) renders the full catalog (71 cards in 4 sections), so card counts below come from home, with category pages and `data/site/catalog.json` used as a cross-check. They agree: the 16 specialization-module cards (8 "מערכת העיכול: ..." and 8 "בריאות האישה ...") have no blurb, lecturer, hours or lessons in either source, so they really are title-only cards.

---

## 1. Catalog card blurb

### 1.1 Card anatomy (fixed order)

```
### <title>
<blurb: 0-11 lines>
<lecturer name(s) - bare, no "מרצה:" label>
<N> שעות אקדמיות
<N> שיעורים
למידע על ה<קורס|סדנה|הרצאה>   מעבר ל<קורס|סדנה|הרצאה>
```

Fill rate over the 71 home cards: blurb 37, lecturer 43, hours 24, lessons 32, button pair 47. Any field can be missing. A card never mentions price or dates.

- **Lecturer line**: the name only, with title if they have one: «ד"ר רון יפה». For several lecturers, commas plus "ו" before the last name: «דבורי גתי יוסף, תהל עלמה בארי ושירה קליין», «עדי וואנו, דבורי גתי יוסף, אמיר פרלמן». One card adds a role after a hyphen: «ניצן פרימור - רוקח ראשי ומנכ"ל נווה פארמה». The odd one «פאנל מומחים התחום» is a typo that should not be copied.
- **Hours / lessons**: always the plural template, even for 1: «1.7 שעות אקדמיות», «1 שעות אקדמיות», «1 שיעורים». This is a template artifact. Keep the "N שעות אקדמיות" / "N שיעורים" shape. Decimals are allowed («1.5 שעות אקדמיות»).

### 1.2 Two blurb families, kept separate

| Family | Where | Cards with blurb | Words min / median / max | Lines | Sentences |
|---|---|---|---|---|---|
| **A. Course-card pitch** | section «קורסים למטפלים» (39 cards) | 19 | 6 / 27 / 45 | 1 line in 14, 2 lines in 3, 3 lines in 2 | 1 sentence in 14/19 |
| **B. Pasted course description** | «סדנאות לשוחרי בריאות ומטפלים» (3 of 4), «הרצאות בנושאי בריאות» (10 of 21), «ספריית זהב» (5 of 7) | 18 | 10 / 54 / 102 | 3-11 lines (only one lecture card has a 1-line blurb) | 1-9 |
| All cards | | 37 | **6 / 32 / 102** | | |

Family B is not written for the card. On every LMS page checked (30, both families), the card blurb is the same text as the LMS page description (section 4). The card simply shows the LMS excerpt, so its voice is the voice of the course description (questions, "we", "!"). **When writing a new card, write family A.**

### 1.3 Family A formulas (19 blurbs, with counts)

| # | Opener formula | Count | Example (verbatim) |
|---|---|---|---|
| F1 | **"ה<קורס/תוכנית> [היחיד/המלאה/הייחודית/המעמיק] ש<verb>..."**: a definite noun plus a relative clause, one long sentence | 7 | «התוכנית המלאה שתגלה לכם איך לפענח תוצאות בדיקות מעבדה בקלות...», «הקורס היחיד שמלמד איך להפוך את הפגישה הראשונה להזדמנות...» |
| F2 | **Infinitive opener** (no subject) | 5 (blood-urine, fungi, and the 3 specializations) | «לקרוא בין השורות מה שרופאים לא רואים...», «לדעת להשתמש בהן נכון ולהביא תוצאות אמיתיות למטופלים שלכם», «ללמוד ממומחים איך לטפל בבעיות עיכול מורכבות» |
| F3 | **Specialization slogan + infinitive line** (2 lines, no final period, the first line ends with "!") | 3 (identical first line) | «להפוך ממטפל כללי למומחה אמיתי!» / «ללמוד ממומחים איך לטפל בבעיות נשיות מורכבות» |
| F4 | **"<English brand> - <noun phrase>"** | 2 | «Keto Next - תוכנית מקיפה למטפלים שרוצים להבין לעומק...», «Metabolic Prescription - גישה מותאמת אישית לחסימת מסלולים מטבוליים של סרטן ספציפי» |
| F5 | **Plural imperative** | 1 | «למדו לזהות את מקור התסמינים...» |
| F6 | **Noun-phrase tagline** (no verb, no period) | 2 | «פענוח השורש התודעתי של תסמיני הגוף», «פריצת דרך למטפלים מובילים ברפואת גוף - נפש - רוח» |
| F7 | **Category noun "קורס המשך למטפלים המעוניינים..."** | 1 | «קורס המשך למטפלים המעוניינים להעמיק בתוספי תזונה טיפוליים מתקדמים...» |
| F8 | Third-person summary («קורס "ארומתרפיה מעשית" בהנחיית ... מציע ...») | 1 | A partner course (doTERRA). It reads like an outside summary and is the odd one out, so do not imitate it. |

(F2 counts the 3 specialization cards through their second line, so F2 and F3 overlap.)

**Inner structure of F1/F2 (the main formula):**
- A chain of 2-4 parallel verbs (infinitives or present tense) joined by commas, with "ו" on the last: «לפענח תוצאות בדיקות מעבדה בקלות, לזהות את הסיבות הסמויות לבעיות רפואיות , ולתכנן טיפול מותאם אישית», «להבין מראש את נטיות הבריאות שלו, לזהות תהליכים פיזיולוגיים חשובים ולבנות תפריטים מותאמים אישית». On average 1.5 commas per blurb, up to 4.
- Each verb is a professional skill aimed at **the patient** (מטופל appears in 11 of 19 blurbs): «מצב המטופל», «לכל מטופל», «למטופל שלכם», «לקרוא את המטופל».
- Adjective triplets close the chain: «עם כיוון טיפולי ברור, מדויק ובטוח יותר», «בצורה קלה, מדויקת ופרקטית», «לבחור תוספים בטוחים ומדויקים».
- A pain-removal triplet with "מבלי / בלי" (once, the longest blurb): «מבלי לבזבז זמן מיותר, בלי להיות תלוי בהפניות הרופא, ובלי לשבור את הראש...».
- Recurring phrases: «שכל מטפל חייב להכיר» (2 cards), «תוצאות אמיתיות» / «תוצאות טיפוליות אמיתיות», «כבר מהמפגש הראשון», «להעצים את האפקט הטיפולי».
- Ending: a period in 13/19 (the rest are taglines with no final punctuation). Family A never uses "?" and uses "!" only in the F3 slogan.

**Address form (family A):** 12 of 19 have no direct address (impersonal infinitives or "the course that..."), 4 use second person plural («לכם», «שלכם», «ואיך תשלבו את הכלי הזה בקליניקה ותקפיצו»), 2 use second person singular («ומכניס אותך», «ומקנה לך»), and 1 uses "we the therapists" («שמצעיד אותנו , המטפלים»). Mixing within one blurb happens (the fungi blurb: «שלכם» plus «תשלבו»). **Default: impersonal or plural.**

**Facts in the blurb:** almost none. Numbers appear only as content hooks («דרך 30 צמחי הליבה החשובים», «12 מפגשים מקוונים»). The lecturer, hours and lessons sit on their own lines, never inside the blurb. Exception: family B blurbs name the lecturer in running text («ענת בבצ'יק תציג...», «אמיר פרלמן חושף...»).

**Punctuation:** a spaced hyphen " - " is used as a dash inside blurbs (8 times, never an en dash): «- הכל דרך אבחון מקצועי של כף היד והציפורניים.», «שיתוף פעולה מלא - כדי להביא...». Hebrew quotes use straight double quotes («"ניקוי רעלים"», «"סימפוניית התאים"»). Quirks not to copy: a space before a comma («לבעיות רפואיות , ולתכנן»), a space before closing quotes.

### 1.4 Verbatim blurbs (24), with card title

Course cards (family A). They appear on `A/` and `A/course-category/התמחות-מערכת-העיכול` and are repeated on the LMS page named in the right column.

| Card title | Blurb | Words | LMS page |
|---|---|---|---|
| קורס מאסטר בדיקות מעבדה | «התוכנית המלאה שתגלה לכם איך לפענח תוצאות בדיקות מעבדה בקלות, לזהות את הסיבות הסמויות לבעיות רפואיות , ולתכנן טיפול מותאם אישית למטופל שלכם מבלי לבזבז זמן מיותר, בלי להיות תלוי בהפניות הרופא, ובלי לשבור את הראש על ראיית התמונה השלמה של המטופל.» | 42 | /courses/מאסטר-בדיקות-מעבדה |
| קורס פענוח בדיקות דם ושתן | «לקרוא בין השורות מה שרופאים לא רואים, לקבל מפת דרכים ברורה על מצב המטופל ולהתחיל טיפול עם כיוון טיפולי ברור, מדויק ובטוח יותר.» | 23 | /courses/פענוח-בדיקות-דם-ושתן |
| קורס איבחון כפות ידיים וציפורניים | «למדו לזהות את מקור התסמינים והקשיים הפיזיים והנפשיים, לקבל תמונה מלאה על המטופל, ולהציע המלצות מדויקות לשיפור בריאותו - הכל דרך אבחון מקצועי של כף היד והציפורניים.» | 27 | /courses/אבחון-בכפות-הידיים-ובציפורניים |
| קורס צמחי מרפא למטפלים | «התוכנית הייחודית שמפשטת את עולם צמחי המרפא ומתרגמת אותו לשיטה פרקטית, קלה ליישום ומחוברת למציאות הקלינית, דרך 30 צמחי הליבה החשובים שכל מטפל חייב להכיר.» | 25 | /courses/קורס-צמחי-מרפא-למטפלים |
| קורס פטריות מרפא | «לדעת להשתמש בהן נכון ולהביא תוצאות אמיתיות למטופלים שלכם» / «אמיר פרלמן חושף סודות מקצועיים מבתי הגידול במזרח שמעטים יודעים» / «ואיך תשלבו את הכלי הזה בקליניקה ותקפיצו את תוצאות הטיפול בכל מטופל.» | 31 | /courses/קורס-פטריות-מרפא |
| קורס תוספי תזונה יישומי | «הקורס שמעניק את היסודות שכל מטפל חייב להכיר, ומכניס אותך לעולם תוספי התזונה הפופולרי, שמאפשר להמשיך את ההשפעה שלך גם מחוץ לקליניקה, לבחור תוספים בטוחים ומדויקים ולהעצים את האפקט הטיפולי לכל מטופל.» | 32 | /courses/קורס-תוספי-תזונה-יישומי |
| קורס תוספי התזונה המיוחדים מבוססי מחקר | «קורס המשך למטפלים המעוניינים להעמיק בתוספי תזונה טיפוליים מתקדמים, עם סקירה עדכנית של מחקרים קליניים, חידושים בתחום והבנה מעמיקה של מה שעומד מאחורי התוספים המתקדמים ביותר.» | 26 | /courses/קורס-תוספי-תזונה-מיוחדים-עם-רון-יפה |
| קורס תזונה לפי סוג הדם יישומי | «הקורס שמלמד איך לנצל את סוג הדם כנקודת פתיחה גבוהה מול המטופל, להבין מראש את נטיות הבריאות שלו, לזהות תהליכים פיזיולוגיים חשובים ולבנות תפריטים מותאמים אישית בצורה קלה, מדויקת ופרקטית.» | 30 | /courses/תזונה-לפי-סוג-דם |
| קורס תזונה קטוגנית טיפולית | «Keto Next - תוכנית מקיפה למטפלים שרוצים להבין לעומק את מנגנוני הקטוזיס, לבנות תפריטים טיפוליים, למדוד קטונים ולהתאים תזונה לכל מטופל, עם כל הידע המחקרי והקליני העדכני ביותר.» | 28 | /courses/תזונה-קטוגנית-הדרכה-למטפלים |
| קורס התשאול המרפא | «הקורס היחיד שמלמד איך להפוך את הפגישה הראשונה להזדמנות לבסס קשר חזק ואמון עם המטופל, להבין אותו לעומק ולהניע אותו לשיתוף פעולה מלא - כדי להביא תוצאות טיפוליות אמיתיות כבר מהמפגש הראשון.» | 32 | /courses/סדנת-התשאול-המרפא |
| קורס מסע התפתחות הנפש | «הקורס המעמיק שמחבר בין חוויות ההתפתחות של המטופל להתנהגויות והאתגרים שהוא מביא לקליניקה, חושף את שורש הדפוסים הרגשיים ומקנה לך כלים לקרוא את המטופל, להבין את מקור הבעיה וליצור לו חוויה מתקנת.» | 32 | /courses/מסע-התפתחות-הנפש-מחוויות-ילדות-לאתגרי |
| קורס התמודדות עם הטראומה הלאומית של המלחמה | «הקורס שיעניק לכם את הכלים החיוניים לסייע למטופלים בהתמודדות עם המשבר שיצרה המלחמה.» | 13 | /courses/דרכי-התמודדות-עם-הטראומה-הלאומית |
| המסע אל רפואת התודעה | «פריצת דרך למטפלים מובילים ברפואת גוף - נפש - רוח» / «קורס יסוד שמצעיד אותנו , המטפלים, במעלה סולם ההתפתחות, כך שנוכל להעביר את המטופלים שלנו תהליכי עומק וטרנספורמציה במישור הגופני, הרגשי והתודעתי- רוחני.» / «קורס בסיס ממנו ניתן להמשיך למסלול הכשרה דו שנתי ב 'רפואת תודעה'» | 45 | /courses/מסע-אל-רפואת-התודעה |
| קורס שפת התסמינים | «פענוח השורש התודעתי של תסמיני הגוף» | 6 | /courses/שפת-התסמינים-פענוח-השורש-התודעתי-של |
| התמחות בטיפול אינטגרטיבי לחולי סרטן | «להפוך ממטפל כללי למומחה אמיתי!» / «ללמוד ממומחים איך לטפל בחולי סרטן ולהעצים את סיכויי ההחלמה שלהם» | 16 | /courses/מסלול-התמחות-טיפול-אינטגרטיבי-לחולי-ס |
| התמחות מערכת העיכול | «להפוך ממטפל כללי למומחה אמיתי!» / «ללמוד ממומחים איך לטפל בבעיות עיכול מורכבות» | 12 | /courses/מסלול-התמחות-במערכת-העיכול |
| השתלמות הגישה המטבולית לטיפול בסרטן שד | «Metabolic Prescription - גישה מותאמת אישית לחסימת מסלולים מטבוליים של סרטן ספציפי» | 12 | /courses/metabolic-prescription |

(The other two family-A blurbs are «התמחות בריאות האישה», built like the other specializations, and the doTERRA partner card, F8.)

Lecture, workshop and archive cards (family B; on `A/` and `A/course-category/הרצאות`, `A/course-category/סדנאות-לשוחרי-בריאות-ומטפלים`, `A/course-category/ספריית-זהב`):

| Card title | Blurb (verbatim) |
|---|---|
| הרצאה “בין שבר לקשר” | «מה עושים כשהמטופל דיבר על הכל והגוף עדיין לא מרפה?» (home only, 10 words, 1 line) |
| הדרך אל האושר | «הרצאה עם אנרגיות חיוביות בה נגלה את מדע הפסיכולוגיה החיובית» / «נושא האושר נחקר במדעי הפסיכולוגיה החיובית.» / «ענת בבצ'יק תציג את ממצאי המחקר ואת המודל להגברת אושר שנבנה בעקבות המחקר.» / «בהרצאה תקבלו כלים מעשיים להגברת האושר - ליישום עצמי, ולעבודה טיפולית בקליניקה» |
| סודות המיצוי של צמחי מרפא | «הכרת 6 שיטות מיצוי של צמחים.» / «איך נדע לבחור את המיצוי הנכון לכל מטרה טיפולית?» / «הטבה בלעדית לחברי מועדון המטפלים.» |
| פרחי באך ופתרונות טבעיים להפרעות שינה | «האם אתם מתהפכים במיטה לילה אחר לילה?» / «מרגישים עייפים ומותשים במהלך היום?» / «ללא תרופות, ללא תופעות לוואי, ועם תוצאות מדהימות!» |
| סדנת נשימות מרפאות | «נשימה נכונה היא האמצעי הפשוט והמהיר ביותר -» / «לשמירה על בריאות ומניעת מחלות» / «לאיזון מגוון תסמינים פיזיים ונפשיים» / «לחיזוק האנרגיה» / «להורדת מתח וחרדה ולשיפור שינה» |
| קורס התמקדות להסמכה 2025 | «התמקדות» / «להקשיב לחוכמת הלא מודע» / «קורס מעשי למטפלים ליצירת טרנספורמציה עמוקה בקליניקה» |
| קורס פרחי באך – חלק א | «בואו להיות מומחים בתחום פרחי באך.» / «קורס לימודים מקצועי ויחודי של פרחי באך» |

---

## 2. Titles

**Rule 0: the catalog card title is the canonical course name.** The LMS page H1 is identical to the card title for all 62 LMS pages. WooCommerce product names (`A/product/...`) and landing heroes use other, often longer variants (section 2.4).

Length over the 71 card titles: **2 / 5 / 14 words** (min / median / max). Title punctuation: 21 colons, 4 "?", 2 en dashes, 1 pipe, 0 "!".

### 2.1 Patterns by catalog section (counts out of 71)

| Pattern | Count | Where | Real titles |
|---|---|---|---|
| **"קורס" + subject [+ qualifier]** | 20 | therapist courses (16) + archive (4) | «קורס פטריות מרפא», «קורס צמחי מרפא למטפלים», «קורס תוספי תזונה יישומי», «קורס תזונה לפי סוג הדם יישומי», «קורס תזונה קטוגנית טיפולית», «קורס מאסטר בדיקות מעבדה», «קורס פרחי באך למתקדמים», «קורס פרחי באך – חלק א», «קורס התמקדות להסמכה 2025», «קורס הסמכה בפרחי באך בדגש טיפול בטראומה», «קורס ארומתרפיה מעשית עם הפרוטוקולים של דוטרה» |
| **Specialization module "<Area>: <topic>"** (colon subtitle; the topic is a comma list or "X ו-Y") | 16 | under each "התמחות" | «מערכת העיכול: כבד וכיס מרה», «מערכת העיכול: פה, ושט, קיבה, הליקובטר פילורי», «מערכת העיכול: מחלות מעיים קרוהן וקוליטיס», «בריאות האישה: איזון הורמונלי והפרעות וסת ומחזור», «בריאות האישה: פריון נשים», «בריאות האישה: מנופאוזה» (one comma variant: «בריאות האישה בגיל השלישי, אנטי אייג’ינג») |
| **"התמחות" + field** | 3 | | «התמחות מערכת העיכול», «התמחות בריאות האישה», «התמחות בטיפול אינטגרטיבי לחולי סרטן» |
| **"השתלמות[:]" + the specific protocol or approach** | 2 | | «השתלמות: הפרוטוקול המלא לטיפול בכבד שומני», «השתלמות הגישה המטבולית לטיפול בסרטן שד» |
| **"סדנת" + subject** | 4 (all 4 workshops) | | «סדנת נשימות מרפאות», «סדנת ניקוי רעלים לכל החיים», «סדנת תזונה קטוגנית קבוצתית», «סדנת לחיות נכון לפי סוג הדם שלך» |
| **"הרצאה" prefix** (colon or quotes) | 2 | | «הרצאה: אינטראקציות בין תרופות לצמחי מרפא ופטריות», «הרצאה “בין שבר לקשר”» |
| **"Topic: hook"** (topic noun, colon, then a claim or question) | 4 | lectures | «פוסטביוטיקה: המהפכה הבאה בבריאות המעיים», «אקותרפיה: הטבע בשירות הריפוי», «אנטי-אייג’ינג וביוהאקינג: מה עובד באמת?», «לא רק בטן: הקשרים הנסתרים בין מערכת העיכול לשלל בעיות בריאות שאנו פוגשים בקליניקה» |
| **Question** | 2 | lectures | «למה תוספי תזונה רבים לא עובדים בקליניקה למרות שיש עליהם מחקרים?», «ציפרלקס ? או צמחי מרפא?» |
| **Claim / how-to / named method, no prefix** | 18 | lectures, gold library, 2 consciousness courses | «הטעות הקריטית שמטפלים עושים בטיפול בנשים», «איך לבנות מוטיבציה ומחויבות אצל מטופלים כבר בפגישה הראשונה», «איך תשיגו גוף צעיר יותר ותשפרו את בריאותכם עם 4 עקרונות פשוטים», «הגוף מדבר בשפת התסמינים», «חיסונים – עובדות בלבד», «סודות המיצוי של צמחי מרפא», «כוח התודעה המרפאה», «המסע אל רפואת התודעה», «להיות מטפל מוביל», «ארומתרפיה רגשית | מגע וריח», «דומה אך שונה בפרחי באך עם ליליה גולובטי» |

By section: «קורסים למטפלים» = 16 "קורס X" + 16 modules + 3 "התמחות" + 2 "השתלמות" + 2 bare names. Workshops = 4/4 "סדנת". Lectures (21) = mostly hooks: claims, questions, "Topic: hook". **The rule: courses are named by subject ("קורס X"), lectures by a hook.**

**Qualifiers that follow the subject in course titles:** «יישומי» (2), «למטפלים», «טיפולית», «מעשית», «למתקדמים», «– חלק א», «להסמכה 2025», «מבוססי מחקר», «בדגש טיפול בטראומה», «עם הפרוטוקולים של דוטרה». The lecturer appears in a title only with "עם": «דומה אך שונה בפרחי באך עם ליליה גולובטי».

### 2.2 Separators

- **Colon** = topic, then a subtitle or hook (modules, "השתלמות:", "הרצאה:", lectures).
- **En dash "–"** = a part or a qualifier: «קורס פרחי באך – חלק א», «חיסונים – עובדות בלבד».
- **Curly quotes** around a lecture's evocative name: «הרצאה “בין שבר לקשר”».
- **Pipe** once: «ארומתרפיה רגשית | מגע וריח».
- No "!" in any card title. Landing heroes do use one: «פטריות? מרפא!», «חיסונים - עובדות בלבד!».

### 2.3 Webinar titles (8 pages under `A/<slug>-webinar`, `A/webinar-...`)

An eyebrow, then the title. The eyebrow is «הזמנה לוובינר» on 6 pages (5 of the 8 webinar pages plus the landing A/not-only-belly) and «הרצאה למטפלים» on 1. The two 2025 pages (A/keto-webinar, A/lab-check-webinar) open with a pain headline instead. Titles:
- How-to: «איך לבנות מוטיבציה ומחויבות אצל מטופלים כבר בפגישה הראשונה» (A/webinar-healling-questioning)
- Topic: angle: «אנטי־אייג’ינג וביוהאקינג: איך להבחין בין חדשנות מקצועית לבין שיווק מבריק» (A/webinar-anti-aging-biohacking)
- Claim plus tension: «הגוף מדבר בשפת התסמינים ולמה רוב המטפלים שומעים רק חצי משפט» (A/symptoms-language-webinar)
- Short poetic name: «בין שבר לקשר» (A/bach-trauma-webinar), «הטבע בשירות הריפוי» (A/webinar-ecotherapy)
- Quoted promise: «״איך תשיגו גוף צעיר יותר ותשפרו את בריאותכם עם 4 עקרונות פשוטים״» (A/webinar-cleansing)
- In product names, a webinar is prefixed «וובינר –»: «וובינר – אנטי־אייג’ינג וביוהאקינג». In LMS lesson lines it is «וובינר :».

### 2.4 Same course, different surfaces (one example per row)

| Card / LMS title | Product name (A/product/...) | Landing hero |
|---|---|---|
| «קורס תזונה קטוגנית טיפולית» | «Keto Next – תזונה קטוגנית טיפולית» | «תזונה קטוגנית טיפולית Keto Next» |
| «קורס שפת התסמינים» | «שפת התסמינים – פענוח השורש התודעתי של תסמיני הגוף» | «שפת התסמינים» + «פענוח השורש התודעתי של תסמיני הגוף» |
| «קורס מסע התפתחות הנפש» | «מסע התפתחות הנפש: מחוויות ילדות לאתגרי בריאות הנפש» | «מסע התפתחות הנפש» + «מחווית ילדות לאתגרי בריאות הנפש» |
| «קורס התמודדות עם הטראומה הלאומית של המלחמה» | «דרכי התמודדות עם הטראומה הלאומית» | «דרכי התמודדות בקליניקה עם "הטראומה הלאומית" של המלחמה» |
| «קורס התשאול המרפא» | «סדנת התשאול המרפא» | «התשאול המרפא» |
| «קורס תוספי התזונה המיוחדים מבוססי מחקר» | «קורס תוספי תזונה מיוחדים מבוססי מחקר עם רון יפה» | (none) |

Pattern: the **card** carries "קורס" plus a short subject, the **product** drops "קורס" and may add a brand, "עם <lecturer>" or a dash/colon subtitle, and the **landing** splits the name into title plus subtitle.

Spelling note: «איבחון» (42 uses, including the category «איבחון ובדיקות מעבדה» and the card «קורס איבחון כפות ידיים וציפורניים») coexists with «אבחון» (101 uses). Catalog labels use «איבחון».

---

## 3. Subtitles / taglines

### 3.1 On cards
There is no separate subtitle field. In 9 cards the **first blurb line works as a tagline**: short, no final period, verbless or infinitive.

- «פענוח השורש התודעתי של תסמיני הגוף» (קורס שפת התסמינים)
- «להפוך ממטפל כללי למומחה אמיתי!» (3 specializations)
- «Metabolic Prescription - גישה מותאמת אישית לחסימת מסלולים מטבוליים של סרטן ספציפי»
- «פריצת דרך למטפלים מובילים ברפואת גוף - נפש - רוח»
- «להקשיב לחוכמת הלא מודע» (under the repeated word «התמקדות»)
- «לדעת להשתמש בהן נכון ולהביא תוצאות אמיתיות למטופלים שלכם»
- «מה עושים כשהמטופל דיבר על הכל והגוף עדיין לא מרפה?» (lecture)

### 3.2 On LMS course pages
Again no separate subtitle. The description directly under the price box is the card blurb word for word (section 4), so the tagline line above plays that role (for example «פענוח השורש התודעתי של תסמיני הגוף» on `/courses/שפת-התסמינים-פענוח-השורש-התודעתי-של`).

### 3.3 Landing hero subtitle, which is where the card blurb comes from
The card blurb is usually the landing page's hero subtitle (the H2 under the title), copied as is or rewrapped as "הקורס ש...":

| Landing | Hero subtitle (verbatim) | Card blurb |
|---|---|---|
| A/master-lab | «התוכנית המלאה שתגלה לכם איך לפענח תוצאות בדיקות מעבדה בקלות, לזהות את הסיבות הסמויות לבעיות רפואיות ולתכנן טיפול מותאם אישית למטופל שלכם...» | the same text |
| A/fungus | «לדעת להשתמש בהן נכון ולהביא תוצאות אמיתיות למטופלים שלכם» | line 1 of the card |
| A/symptoms-language | «פענוח השורש התודעתי של תסמיני הגוף» | the whole card |
| A/focusing | «להקשיב לחוכמת הלא מודע» | card line 2 |
| A/consciousness-journey | «פריצת דרך למטפלים מובילים ברפואת גוף-נפש-רוח» | card line 1 (spacing differs) |
| A/national-trauma | «הכלים החיוניים לסייע למטופלים בהתמודדות עם המשבר שיצרה המלחמה» | card = «הקורס שיעניק לכם את» + this |
| A/bloodtype-applied | «למדו איך סוג הדם נותן לכם נקודת פתיחה גבוהה מול המטופל...» | card = «הקורס שמלמד איך לנצל את סוג הדם כנקודת פתיחה גבוהה מול המטופל...» |

Other hero subtitle shapes (all verbatim):
- Infinitive promise: «לדעת בדיוק מה עובר על המטופל שלך עוד לפני שהוא אמר מילה» (A/hands-nails)
- Noun phrase: «הקורס המקיף לאבחון מתקדם» (A/lab-master), «כלי איבחון למטפלים המסייע לקבל תמונה מקיפה על המטופל שלכם» (A/diagnosis-hands-nails)
- Provocation: «הידע הקליני שגוגל לא יגלה לך» (A/keto-next-2)
- Program length: «7 שבועות לבניית הרגלים תומכי ניקוי שתוכלו באמת לחיות איתם» (A/cleansing)
- Format and lecturer: «סדנה מעשית בזום בהנחיית דבורי גתי-יוסף» (A/live-blood-type), «עם הפרוטוקולים של doTERRA» (A/practical-aromatherapy)

### 3.4 Webinar hero subtitle, date line and logistics line (a fixed stack)
```
## הזמנה לוובינר
## <title>
## <subtitle: "וובינר <עומק|מקצועי> ל<מטפלים...> ש..." or an angle>
## יום <weekday> | DD.MM.YY | בשעה 20:00 | בזום
## <logistics, pipe-separated>
## לחצו כאן ו<verb>
[button]
```
- Subtitles: «וובינר עומק למטפלים שחושף איך תסמין גופני נוצר מתודעה ואיך מזהים את השורש במקום לטפל שוב ושוב בסימפטום», «וובינר מקצועי למטפלות ולמטפלים בהנחיית דבורי גתי יוסף | מועדון המטפלים», «מה באמת עובד, מה עדיין שנוי במחלוקת, ומה פשוט נראה מרשים מבחוץ», «אקותרפיה כמשאב טיפולי חיוני בתקופה של טראומה, עומס ושחיקה».
- Date line: 9 occurrences, always 20:00, always pipes: «יום חמישי | 30.04.26 | בשעה 20:00 | בזום», «יום רביעי | 11.03.26 | שעה 20:00».
- Logistics: «השתתפות ללא עלות | מספר המקומות מוגבל | הקלטה לנרשמים», «בזום – מכל מקום שנוח לך | ללא עלות מספר המקומות מוגבל | מיועד למטפלים בלבד», «ההדרכה ללא עלות, אך מספר המקומות מוגבל מהרו להרשם עכשיו ולשריין מקום:» (four variants of «ההדרכה ללא עלות, אך מספר המקומות מוגבל ...»).

---

## 4. LMS course page description (`A/courses/<slug>`, 62 pages)

**Page order** (from the raw crawl; the corpus moved the repeated labels into `_shared.md`): H1 (= card title), then the price box (section 5), «איך מתקדמים?» with the button «רכישת הקורס» or «הצטרפות», then the 3-step help box (section 7), then the **description**, then `**מרצה: <name(s)>**`, then a status block and «## תוכן הקורס», then the lesson list.

- **Description present on 36 of 62** pages. It is missing on 26: all 16 specialization modules (they go straight from price to lesson titles), plus «קורס יסודות התזונה הטבעית», «כוח התודעה המרפאה», «קורס התמקדות», «להיות מטפל מוביל», «סדנת תזונה קטוגנית קבוצתית» and several free lectures.
- **The description equals the catalog card blurb.** On the 30 pages with a lecturer line, 30 of 30 descriptions match the card blurb line for line. There is no LMS-only copy.
- Length on those 30 pages: **12 / 32.5 / 90 words** (min / median / max).
- **Lecturer line** on 36 pages, always bold with the label "מרצה:" even when several lecturers are listed: «**מרצה: ד"ר רון יפה**», «**מרצה: דבורי גתי יוסף ונוני שושתרי**», «**מרצה: פאנל מומחים התחום**».

Verbatim descriptions (10), with page:
1. /courses/מאסטר-בדיקות-מעבדה: «התוכנית המלאה שתגלה לכם איך לפענח תוצאות בדיקות מעבדה בקלות...» (42 words, as on the card)
2. /courses/סדנת-התשאול-המרפא: «הקורס היחיד שמלמד איך להפוך את הפגישה הראשונה להזדמנות לבסס קשר חזק ואמון עם המטופל...»
3. /courses/פענוח-בדיקות-דם-ושתן: «לקרוא בין השורות מה שרופאים לא רואים, לקבל מפת דרכים ברורה על מצב המטופל...»
4. /courses/מסלול-התמחות-בבריאות-האישה: «להפוך ממטפל כללי למומחה אמיתי!» / «ללמוד ממומחים איך לטפל בבעיות נשיות מורכבות»
5. /courses/קורס-התמקדות-להסמכה-2025: «התמקדות» / «להקשיב לחוכמת הלא מודע» / «קורס מעשי למטפלים ליצירת טרנספורמציה עמוקה בקליניקה»
6. /courses/חיסונים: «למה משרד הבריאות מוסיף עוד ועוד חיסונים לתינוקות וילדים לאורך השנים?» / «מהי הרגולציה הנהוגה להבטחת הבטיחות של חיסונים?» ... «מה המסר שחשוב שאנחנו, המטפלים, נדע להנגיש לציבור ששואל שאלות?» (6 questions in a row)
7. /courses/פוסטביוטיקה-המהפכה-הבאה-בבריאות-המעי: «בהרצאה נלמד על מהי פוסטביוטיקה?» / «- מהו ההבדל המהותי בין פרוביוטיקה לפוסטביוטיקה» / «על כמוסה אחת של פוסטביוטיקה ששוות ערך ל-500 כמוסות של פרוביוטיקה המכילות 10 ביליון חיידקים!»
8. /courses/לחיות-נכון-לפי-סוג-הדם-שלך: «סוג הדם הוא המפתח הגנטי לבריאות, חיוניות, ומשקל תקין.» / «וובינר מיוחד עם דבורי גתי יוסף, העורכת המדעית של» / «ספרי אכול נכון לפי סוג הדם שלך, ומובילת השיטה בישראל.»
9. /courses/ציפרלקס-או-צמחי-מרפא: «בימים אלה, כשהמתח והחרדה גבוהים, והתרופות הפסיכיאטריות אוזלות מהמדפים,» / «מועדון המטפלים הישראלי מזמין את ציבור המטפלים וקהל שוחר בריאות, להרצאה פוקחת עיניים.» / «על צמחים אלה, לא תשמעו מהרופא שלכם.»
10. /courses/קורס-פרחי-באך-למתקדמי: «יש לך תעודת הסמכה בפרחי באך, והכרות עם כל 38 התמציות?» / «אז למה כשהמטופל מולך, מתחילה ההתלבטות:» / «יש הבדל אדיר בין להכיר פרחי באך לבין לשלוט בהם במיומנות של מומחים.»

Two description formulas therefore exist. **Courses** reuse the one-sentence card pitch (family A). **Lectures, webinars and old courses** use a 3-10 line mini-pitch: a pain question (or a run of questions) or a claim, then "בהרצאה / בוובינר / בסדנה זו" plus what you get, sometimes a "!" result line.

**Lesson-list lines** (short labels that a new course page would also need; 1,915 lines in total):
- «שיעור 1 – חלק א», «שיעור 2- חלק ב» (406 lines start with "שיעור N")
- `מצגת: <topic> – <lecturer>` (270 lines start with "מצגת"), for example «מצגת: כבד וכיס מרה – ליליה גולובטי»
- `<topic> – <lecturer>` (about 345 lines end with "– name")
- `דיון קליני <date> – <case>` (73), for example «דיון קליני 22.10.26 – ריר בצואה וליחה תקועה»
- Section headers: «קבצי מידע» (7 plus variants), «הקלטות», «מצגת וחומרי עזר», «תקציר»
- «מפגש 1 - 28.01.2026», and «שיעור לדוגמה» appended to a free preview lesson (6)

---

## 5. Price lines

### 5.1 LMS course page (`A/courses/...`)
Two labeled rows, **guest price first, member price second** (order confirmed in the raw crawl):
```
עלות לאורחים שאינם חברי מועדון המטפלים
980 ₪
עלות לחברי מועדון המטפלים
490 ₪
איך מתקדמים? [רכישת הקורס]
```
- Number format: digits, a thousands comma, **₪ after the number with a space**, no decimals: «2,070 ₪», «10,260 ₪», «49 ₪», «1 ₪».
- 46 pages have a guest/member pair. 24 of them are exactly **half** (980/490 on all 16 modules; 4,800/2,400; 5,600/2,800; 10,260/5,130), and 18 are **guest = member + 600** (2,070/1,470, 2,160/1,560, 3,540/2,940, 8,040/7,440). The remaining 4 are irregular (980/790, 2,066/1,470, 1,200/660, 49/1).
- **«חינם»** appears on 7 pages. Once it is the member price under a guest price (/courses/הטיפול-בתסמונת-המעי-הרגיש-דרך-ציר-מעי-מ: «49 ₪» then «חינם»). On 6 free lectures it is the LearnDash price tag, next to «הכנס כדי להצטרף» (a platform default in masculine singular, not house voice); 5 of those 6 also carry the members-only line below.
- **Members-only, no price** (10 pages): «הקורס פתוח לחברי מועדון המטפלים בלבד - ללא עלות להשתתפות בקורס».
- The button under the price is «רכישת הקורס» (paid) or «הצטרפות» (4 pages: a free lecture, a partner course, the VIP area).

### 5.2 Product pages (WooCommerce, `A/product/...`)
₪ **before** the number, with 2 decimals: «₪1,200.00», «₪980.00», «₪19.90», «₪0.00». The product page shows the guest price only.

### 5.3 Landing price boxes (context for the short lines; layout belongs to another lane)
Box headings (counts): «מחיר מיוחד» 30, «במחיר הטבה» 21, «מחיר למצטרפים חדשים» 18, «מחיר מיוחד למצטרפים» 15, «במחיר רגיל» 5, «מחיר מבצע למצטרפים חדשים» 3. Sub-lines: «כולל שנת חברות במועדון» 21, «לחברי מועדון המטפלים» 37, badge «הכי משתלם» 4. Installments as a bullet under the price: «- או 216 ₪ ב-10 תשלומים» («ב-10 תשלומים» 35 times, «ב-12 תשלומים» 4 times). The main price figures are missing in the corpus (the page renders an empty «₪»; they were probably filled by a script), so the full-price line format on landings is **unverified**.

Club pages also write ש"ח: «55 ש”ח לחודש בלבד», «✓ מסלול רגיל - 50 ש"ח לחודש.», next to «הצטרפו לקהילת הבריאות – 55 ₪ לחודש».

---

## 6. Buttons

Source: `references/lexicon.json` `buttons`: **135 texts, 277 page-uses**. It excludes the review-form «לבטל» (40) and LMS chrome («הצטרפות», «רכישת הקורס»). 112 texts are calls to action; 19 are category tabs and 4 are navigation or a phone number.

### 6.1 Families

| Family | Texts | Page-uses | Real examples (page count) |
|---|---|---|---|
| **A1 "אני רוצה להצטרף ..."** (join) | 7 | 53 | «אני רוצה להצטרף!» (21), «אני רוצה להצטרף עכשיו !» (15), «אני רוצה להצטרף עכשיו» (13), «אני רוצה להצטרף לצוות המומחים!» |
| **A2 "אני רוצה" + identity or outcome** | 16 | 42 | «אני רוצה להיות מטפל מוביל!» (14), «אני רוצה לשדרג את הטיפול שלי!» (8), «אני רוצה להוביל!» (3), «אני רוצה לקחת את הקליניקה שלי לרמה הבאה!», «אני רוצה לטפל הוליסטית!», «אני רוצה להוביל בבריאות האישה!» |
| **A3 "אני רוצה לקבל ..."** (the value) | 5 | 24 | «אני רוצה לקבל את כל הטוב הזה!» (13), «אני רוצה לקבל את הידע הזה!» (6), «אני רוצה לקבל את השיטה!» (3), «אני רוצה גישה לכל זה» |
| **A4 mastery "אני רוצה לשלוט ב<X>" / "לדעת ל<verb>"** | 11 | 13 | «אני רוצה לשלוט בצמחי מרפא», «אני רוצה לשלוט בפענוח בדיקות מעבדה», «אני רוצה לדעת לפענח!», «אני רוצה לדעת לאבחן!» |
| **A5 "אני רוצה ללמוד על/עם ..."** | 4 | 5 | «אני רוצה ללמוד על התפתחות הנפש», «אני רוצה ללמוד עם קרן» |
| **A6 "אני רוצה לרכוש ..."** (older pages, one per page) | 19 | 19 | «אני רוצה לרכוש את הקורס ״מאסטר בדיקות מעבדה״», «אני רוצה לרכוש כלים לתשאול מרפא» |
| **A7 register or participate** | 9 | 10 | «אני ממש רוצה להרשם» (2), «אני רוצה להרשם להדרכה על תזונה קטוגנית», «אני ממש רוצה את הסדנה הזאת!» |
| **B "כן, ..."** (webinars and lectures) | 7 | 14 | «כן, אני רוצה להרשם לוובינר» (5), «כן, אני רוצה לצפות בהרצאה», «כן, אני רוצה לשמור מקום בוובינר», «כן, זה בדיוק מה שאני צריך/ה» |
| **C fit or reaction** | 9 | 15 | «הקורס הזה לגמרי בשבילי!» (4), «נשמע מדהים! אני בפנים» (2), «נשמע מקיף ומדויק, צרפו אותי עכשיו» (2), «לי זה מתאים» (2), «זה בול בשבילי, אני בפנים!», «מטורף! אני רוצה להצטרף להתמחות!» |
| **D1 "הבנתי את העניין ואני ממש רוצה את <ה...>"** | 4 | 18 | «הבנתי את העניין ואני ממש רוצה את הקורס» (14), «הבנתי את העניין ואני ממש רוצה את התכנית», «הבנתי את העניין ואני ממש רוצה להרשם להדרכה» (2) |
| **D2 "קדימה, קחו אותי להרשמה ל<...>"** | 4 | 18 | «קדימה, קחו אותי להרשמה לקורס» (14), «קדימה, קחו אותי להרשמה לסדנה», «קדימה, קחו אותי להרשמה להדרכה» (2) |
| **E reader commands the club** | 2 | 4 | «צרפו אותי עכשיו להתמחות!» (3), «שריינו לי מקום בסדנה» |
| **F "ל<noun> >> לחצו כאן[!]"** (registration links, mostly ravpage) | 8 | 10 | «להרשמה >> לחצו כאן!» (2), «להרשמה למועדון >> לחצו כאן» (2), «להצטרפות לקבוצת הווטסאפ >> לחצו כאן!», «לשריון מקום בהדרכה >> לחצו כאן!» |
| **G club voice to the reader** (imperative or infinitive) | 5 | 5 | «הצטרפו לקהילת הבריאות של טבע קלאב», «הצטרפו לקהילת הבריאות – 55 ₪ לחודש», «הרשמו עכשיו», «לחצו להרשמה עכשיו!», «לשריון מקומך בהשתלמות עכשיו!» |
| **H navigation, catalog and tabs** | 23 | 25 | «לקורסים שלנו», «למידע על הקורס», «למידע על הקורס יש ללחוץ כאן», «055-883-8818», plus 19 category tabs (the category name as is) |
| other | 2 | 2 | «אשמח להצטרף לקורס!», «אני מצטרף/ת עכשיו במחיר המיוחד!» |

### 6.2 Rules (measured)
- **The reader speaks.** 95 of 112 CTA texts are in the reader's first person (אני / אותי / לי / שלי / בשבילי). 70 texts (164 uses) open with «אני רוצה».
- **Length:** 2-8 words, median 6.
- **"!"**: on 44 of 112 CTA texts. It is common on desire and identity buttons (A1-A3), absent on B (the "כן, ..." family), D1/D2, A6 and navigation.
- **One page varies its buttons.** Landing pages have 1-9 buttons (median 4.5), and only 3 of 42 repeat a text. Example, A/blood-urine in order: «אני רוצה להצטרף!», «אני רוצה לדעת לפענח!», «אני רוצה להצטרף עכשיו», «אני רוצה לקבל את כל הטוב הזה!», «אני רוצה להיות מטפל מוביל!», «אני רוצה לשדרג את הטיפול שלי!», «אני רוצה להצטרף עכשיו !».
- **Heading plus button is the unit.** 207 of the 243 buttons on landing, webinar and club pages sit directly under a **club-voice heading "לחצו כאן ו<plural imperative>"**, and the button then answers in the reader's voice. Top headings: «לחצו כאן והתקדמו לדור הבא של הטיפול» (18), «לחצו כאן וגלו את המידע החשוב שכל מטפל צריך לדעת» (15), «לחצו כאן ותהיו חלק מקבוצת מטפלים מובילה» (14), «לחצו כאן והצטרפו לקורס מנצח» (13), «לחצו כאן ושדרגו את הקליניקה שלכם» (13), «לחצו כאן והפכו למטפלים מובילים!» (13), «לחצו כאן ולמדו מהמומחה» / «...מהמומחית» (7 / 6). Verbs after "לחצו כאן ו": הצטרפו 49, הפכו 45, התקדמו 18, גלו 17, למדו 15, תהיו 14, שדרגו 13, רכשו 12. The formula `לחצו כאן והפכו למומחים ב<field>` appears once per topic.
- **D1/D2 are a two-step pair on the same page**: an early «הבנתי את העניין...» under «לחצו כאן וגלו את המידע החשוב שכל מטפל צריך לדעת», and a late «קדימה, קחו אותי...» under «לחצו כאן והתקדמו לדור הבא של הטיפול» (for example A/consciousness-journey, A/diagnosis-hands-nails).
- **Catalog card buttons** are fixed pairs by type: «למידע על הקורס» + «מעבר לקורס» (22 cards), «למידע על הסדנה» + «מעבר לסדנה» (4), «למידע על ההרצאה» + «מעבר להרצאה» (3), or «מעבר להרצאה» alone (18 lectures with no info page). «למידע על» goes to the landing page and «מעבר ל» goes to the LMS page (per the info and course links in catalog.json).
- **Gender:** the default is masculine («אני מצטרף», «אני רוצה להיות מטפל מוביל!»), with occasional slash forms: «כן, זה בדיוק מה שאני צריך/ה», «אני מצטרף/ת עכשיו במחיר המיוחד!», «אני מטפל/ת, אשמח להצטרף למועדון המטפלים».
- **Quirks:** the space before "!" in «אני רוצה להצטרף עכשיו !» (15 pages) is a habit, not a rule: drop it. The site writes «להרשם» more often (20 uses) than «להירשם» (5); write להירשם (`voice.md`, rule 16: their slips are not their style).

---

## 7. Home page, section labels and short member notices

### 7.1 Home hero (A/)
«האקדמיה של» / «טבע קלאב» / «קידום מקצועי ועסקי של הרפואה המשלימה בישראל» / button «לקורסים שלנו». Three short lines and one navigation button. There is no claim, number or exclamation.

### 7.2 Section labels (H2 on home, H1 on category pages, page title "<label> – Teva Club")
- Home sections, in order: «קורסים למטפלים», «סדנאות לשוחרי בריאות ומטפלים», «הרצאות בנושאי בריאות» (the category page H1 is «הרצאות»), «ספריית זהב».
- Course categories (tabs): «איבחון ובדיקות מעבדה», «ארומתרפיה ופרחי באך», «התמחות בטיפול אינטגרטיבי לחולי סרטן», «התמחות בריאות האישה», «התמחות מערכת העיכול», «פטריות וצמחי מרפא», «רפואת תודעה וגופנפש», «תוספי תזונה», «תזונה».
- Lecture categories: «גוף נפש תודעה», «הטיפול במצבי בריאות», «מגוון הרצאות בנושאי בריאות», «פרחי באך», «צמחי מרפא וארומתרפיה», «שיטות איבחון וטיפול» (an empty category).
- Workshop categories: «ניקוי רעלים», «נשימה». Gold library: «ארכיון קורסים», «ספריה לחברי מועדון המטפלים».
- **Label rules:** a plain noun phrase; often a pair joined by "ו" («פטריות וצמחי מרפא»); the audience is named in section labels («למטפלים», «לשוחרי בריאות ומטפלים»); "התמחות" marks a specialization track; one metaphor («ספריית זהב»); no verbs, no punctuation, no adjectives of praise.

### 7.3 Short member notices (tone: polite second person plural, "אנא", WhatsApp is the support channel)
- **Members-only gate** (A/vip-unconnected-alarm, shown on club benefit pages): «התחברות למועדון המטפלים של טבע קלאב» / «עדיין לא חברים במועדון המטפלים?» / «התוכן הזה שמור לחברי מועדון המטפלים הישראלי.» / «הצטרפו לקהילה מקצועית ותוססת ותיהנו מקבוצות דיון, הרצאות מרתקות, ליווי עסקי והטבות בלעדיות.» / button «אני מטפל/ת, אשמח להצטרף למועדון המטפלים» / «חזרה לדף הבית» / «נתקלתם בבעיה?» / «אנחנו זמינים בוואטסאפ לכל שאלה» / «לשיחה עם נציג שירות בוואטסאפ לחצו כאן».
- **LMS help box** (every course page): «רשומים לקורס ולא מצליחים לצפות בתכנים? לחצו כאן» / «1. אינכם רשומים לאקדמיה? - אנא בצעו הרשמה.» / «2. רשומים לאקדמיה? - אנא בצעו התחברות עם אימייל וסיסמא.» / «3. רכשתם קורס זה, ואינכם מצליחים לצפות בתכנים?» / «אנא שלחו הודעת ווטסאפ למועדון במספר [כפתור: 055-883-8818], רשמו לנו את כתובת המייל עמו נרשמתם ושם הקורס אותו רכשתם.» The shape is a question naming the situation, then «אנא» and the action.
- **Members-only or benefit lines:** «הקורס פתוח לחברי מועדון המטפלים בלבד - ללא עלות להשתתפות בקורס», «הטבה בלעדית לחברי מועדון המטפלים.», «לחברי המסלול המשודרג VIP בלבד», «שימוש ללא עלות לחברי מועדון המטפלים.», «25% הנחה קבועה על מוצרי החנות», «קופון 10% הנחה על כל מוצרי החנות», «לפרטים ומימוש ההטבה לחצו כאן» (7 times on A/discounts), «קוד המועדון ניתן לחברי טבע קלאב דרך שירות הלקוחות: 055-883-8818.»
- **Pipe-separated benefit lines:** «הטבות לקליניקה | הטבות אישיות לך ולמטופליך | הטבות מתחלפות לאורך השנה», «פוליסת אחריות מקצועית אישית + צד ג' מוזלת | לחברי מועדון המטפלים 850 ש"ח.»
- **Form and system messages** (A/community): «ההרשמה בוצעה בהצלחה.», «ההרשמה לא נשמרה. אנא נסו שוב.», «נא לוודא תקינות המייל», «סמנו מה שנכון עבורכם», «מייד לאחר שליחת הטופס תועברו לדף סליקה». Post-join line (A/join-club): «לאחר הצטרפותכם, יישלחו אליכם למייל תקנון המועדון, אמנת קהילת המטפלים + תעודת חבר לשנת 2024».
- **VIP card / club welcome** (warmer, the only place with emoji): «ברוכים הבאים ל-Teva Club VIP – הבית למטפלים שרוצים יותר.», «✨ קהילה תומכת: התייעצות עמיתים על מקרים מורכבים ודילמות מהשטח.», «כאן עובדים ברצינות על ההצלחה שלכם. מקצועיות | קהילה | צמיחה», and the join-club welcome «ברוכים הבאים» / «למועדון המטפלים הישראלי» / «כל כך טבעי לנו להיות ביחד».
- **Names the club uses for itself in short lines:** «מועדון המטפלים», «מועדון המטפלים הישראלי», «טבע קלאב», «חברי מועדון המטפלים», «חברי טבע קלאב». The phone number is always «055-883-8818».

---

## 8. Templates (fill-in patterns, each with 2 real examples)

### 8.1 Card blurb (course for therapists, family A). Target 20-35 words, 1 sentence, ends with "."
```
ה{קורס|תוכנית} [{היחיד|המלאה|הייחודית|המעמיק}] ש{מלמד איך|תגלה לכם איך|מעניק|מחבר בין} {skill 1}, {skill 2} ו{skill 3} [{בצורה קלה, מדויקת ופרקטית | כבר מהמפגש הראשון | לכל מטופל}].
```
- «הקורס שמלמד איך לנצל את סוג הדם כנקודת פתיחה גבוהה מול המטופל, להבין מראש את נטיות הבריאות שלו, לזהות תהליכים פיזיולוגיים חשובים ולבנות תפריטים מותאמים אישית בצורה קלה, מדויקת ופרקטית.»
- «הקורס היחיד שמלמד איך להפוך את הפגישה הראשונה להזדמנות לבסס קשר חזק ואמון עם המטופל, להבין אותו לעומק ולהניע אותו לשיתוף פעולה מלא - כדי להביא תוצאות טיפוליות אמיתיות כבר מהמפגש הראשון.»

Variant, infinitive chain (no subject):
```
ל{verb} {object}, ל{verb} {object} ול{verb} {object} [עם/ב{adj}, {adj} ו{adj} יותר].
```
- «לקרוא בין השורות מה שרופאים לא רואים, לקבל מפת דרכים ברורה על מצב המטופל ולהתחיל טיפול עם כיוון טיפולי ברור, מדויק ובטוח יותר.»
- «לדעת להשתמש בהן נכון ולהביא תוצאות אמיתיות למטופלים שלכם»

Variant, specialization card (2 lines, no period on line 2):
```
להפוך ממטפל כללי למומחה אמיתי!
ללמוד ממומחים איך לטפל ב{problem area} [ול{second outcome}]
```
- «להפוך ממטפל כללי למומחה אמיתי!» / «ללמוד ממומחים איך לטפל בבעיות עיכול מורכבות»
- «להפוך ממטפל כללי למומחה אמיתי!» / «ללמוד ממומחים איך לטפל בחולי סרטן ולהעצים את סיכויי ההחלמה שלהם»

Then the fact lines, each on its own line: `{lecturer[, lecturer ו-lecturer]}` / `{N} שעות אקדמיות` / `{N} שיעורים` / `למידע על הקורס` + `מעבר לקורס`.

### 8.2 Title
```
Course:         קורס {subject} [{יישומי|למטפלים|טיפולית|מעשית|למתקדמים|– חלק א|להסמכה YYYY}]
Specialization: התמחות {field}        Module: {field}: {topic}[, {topic}] [ו{topic}]
Short training: השתלמות[:] {the specific protocol/approach}
Workshop:       סדנת {subject}
Lecture:        {topic}: {hook claim or question}   |   {how-to or claim sentence}   |   הרצאה: {subject}
```
- «קורס תוספי תזונה יישומי» · «קורס פרחי באך למתקדמים»
- «מערכת העיכול: כבד וכיס מרה» · «בריאות האישה: איזון הורמונלי והפרעות וסת ומחזור»
- «השתלמות: הפרוטוקול המלא לטיפול בכבד שומני» · «השתלמות הגישה המטבולית לטיפול בסרטן שד»
- «פוסטביוטיקה: המהפכה הבאה בבריאות המעיים» · «הטעות הקריטית שמטפלים עושים בטיפול בנשים»

### 8.3 Subtitle / tagline (under a title on a card, landing hero or webinar)
```
Noun phrase:       {פענוח|פריצת דרך|כלי ...} {of what} [למטפלים ...]
Infinitive promise: לדעת {verb} {object} ול{verb} {result} למטופלים שלכם
Webinar:           וובינר {עומק|מקצועי} ל{מטפלים...} ש{reveals what} | {בהנחיית name} | מועדון המטפלים
```
- «פענוח השורש התודעתי של תסמיני הגוף» · «פריצת דרך למטפלים מובילים ברפואת גוף - נפש - רוח»
- «לדעת להשתמש בהן נכון ולהביא תוצאות אמיתיות למטופלים שלכם» · «לדעת בדיוק מה עובר על המטופל שלך עוד לפני שהוא אמר מילה»
- «וובינר עומק למטפלים שחושף איך תסמין גופני נוצר מתודעה ואיך מזהים את השורש במקום לטפל שוב ושוב בסימפטום» · «וובינר מקצועי למטפלות ולמטפלים בהנחיית דבורי גתי יוסף | מועדון המטפלים»

Webinar date and logistics lines:
```
יום {weekday} | DD.MM.YY | בשעה 20:00 | בזום
השתתפות ללא עלות | מספר המקומות מוגבל | הקלטה לנרשמים
```
- «יום שלישי | 30.06.26 | בשעה 20:00 | בזום» · «יום חמישי | 31.07.25 | בשעה 20:00 | בזום»

### 8.4 LMS course page (description and price block)
```
# {card title}
עלות לאורחים שאינם חברי מועדון המטפלים
{guest:,} ₪
עלות לחברי מועדון המטפלים
{member:,} ₪            ← member = guest/2, or guest − 600 ; or "חינם"
{description = the card blurb, verbatim}
**מרצה: {name[, name ו-name]}**
```
Members-only variant: replace the price rows with «הקורס פתוח לחברי מועדון המטפלים בלבד - ללא עלות להשתתפות בקורס».
- /courses/פענוח-בדיקות-דם-ושתן: «2,070 ₪» / «1,470 ₪» / «לקרוא בין השורות מה שרופאים לא רואים...» / «**מרצה: שרון צור**»
- /courses/הדרך-אל-האושר: «הקורס פתוח לחברי מועדון המטפלים בלבד - ללא עלות להשתתפות בקורס» / «הרצאה עם אנרגיות חיוביות בה נגלה את מדע הפסיכולוגיה החיובית» ... / «**מרצה: ענת בבצ'יק**»

Lecture or webinar description (3-6 lines):
```
{pain question}?
{second pain question or claim}
{"בהרצאה/בוובינר/בסדנה זו" + what you will get}
[{result line with "!"}]
```
- «האם אתם מתהפכים במיטה לילה אחר לילה?» / «מרגישים עייפים ומותשים במהלך היום?» / «גלו כיצד פרחי באך יכולים לשנות את חייכם ולהעניק לכם את השינה המרעננת שאתם כה משתוקקים לה!»
- «הכרת 6 שיטות מיצוי של צמחים.» / «איך נדע לבחור את המיצוי הנכון לכל מטרה טיפולית?» / «הטבה בלעדית לחברי מועדון המטפלים.»

### 8.5 Button (with its heading)
```
## לחצו כאן ו{הצטרפו|הפכו|התקדמו|גלו|למדו|שדרגו} {object in club voice, plural}
[כפתור: אני רוצה {להצטרף|להיות מטפל מוביל|לקבל את X הזה|לשלוט ב-X}!]
```
- «לחצו כאן והפכו למטפלים מובילים!» → «אני רוצה להצטרף עכשיו !» (A/blood-urine; the space before "!" is theirs, drop it when writing)
- «לחצו כאן ושדרגו את הקליניקה שלכם» → «אני רוצה לשדרג את הטיפול שלי!»

Two-step pair (early, then late on the same page):
- «הבנתי את העניין ואני ממש רוצה את הקורס» … later «קדימה, קחו אותי להרשמה לקורס»
- «הבנתי את העניין ואני ממש רוצה להרשם להדרכה» … later «קדימה, קחו אותי להרשמה להדרכה»

Webinar or lecture: `כן, אני רוצה {להרשם לוובינר|לצפות בהרצאה|לשמור מקום בוובינר}`, with no "!":
- «כן, אני רוצה להרשם לוובינר» · «כן, אני רוצה לצפות בהרצאה»

Catalog card: `למידע על ה{קורס|סדנה|הרצאה}` + `מעבר ל{קורס|סדנה|הרצאה}`:
- «למידע על הקורס» + «מעבר לקורס» · «למידע על הסדנה» + «מעבר לסדנה»

---

### Uncertainty and limits
- The card catalog was rebuilt from the home page because the category pages were line-deduplicated. Lecturer detection matched a list of known names, and one card's lecturer line is the typo «פאנל מומחים התחום».
- The LMS price-label order comes from the raw crawl (`data/site/firecrawl/2026-11-15/raw/`). The corpus itself holds the labels only in `_shared.md`.
- The prices on the landing pages are missing (they render as an empty «₪»), so section 5.3 covers labels and installments, not the main price figure.
- The "description = card blurb" finding was verified on the 30 LMS pages that have a lecturer line. The 6 description pages without one (for example the specialization tracks) were checked by eye and match too.
- Button counts are lexicon page counts (a page counts once per text). The heading-above-button counts were computed over the landing, webinar, club and ravpage folders.
