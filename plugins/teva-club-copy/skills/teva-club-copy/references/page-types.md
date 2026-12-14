# Page types: how the academy builds each page

Read from the 42 course landing pages, 8 webinar pages and 4 club pages on 15/11/2026 (`corpus/`). A page is cited as
/slug = https://academy.tevaclub.co.il/slug. Every quote between guillemets is exact and `scripts/check.py` finds it in
the corpus; text in plain double quotes is a pattern with slots or a paraphrase. For sentence-level voice see
`voice.md`; for cards, titles and buttons alone see `short-formats.md`.

## Contents

- 0. Read this first: five facts about the corpus that change how to copy it
- 1. Course landing page template
- <כותרת: שם הקורס או התוצאה>
- <כותרת משנה: משפט הבטחה ארוך, שרשרת תוצאות>
- <שם המוצר: קורס X / לקורס "X">
- לחצו כאן והפכו למומחים ב<תחום>          [כפתור: אני רוצה להצטרף!]
- <השיטה / למה זה עובד>                    (8/16)
- <X יאפשר לכם: / תוביל אתכם:>  8–9 בולטים
- <משפט מסכם כ-H2>                           (4/16)
- לחצו כאן והצטרפו עכשיו לקורס              [כפתור: אני רוצה לקבל את הידע הזה!]
- בוגרים ממליצים
- <שם המרצה> - המרצה והמומחית ל<תחום>
- לחצו כאן ולמדו מהמומחה/ית                 [כפתור: אני רוצה להצטרף עכשיו]
- מה כוללת התוכנית הייחודית:  5–8 תתי-כותרות מודגשות
- לחצו כאן והצטרפו לקורס מנצח               [כפתור: אני רוצה לקבל את כל הטוב הזה!]
- למי הקורס מתאים:  5–7 בולטים
- לחצו כאן ותהיו חלק מקבוצת מטפלים מובילה    [כפתור: אני רוצה להיות מטפל מוביל!]
- סילבוס הקורס
- לחצו כאן ושדרגו את הקליניקה שלכם           [כפתור: אני רוצה לשדרג את הטיפול שלי!]
- בוגרים ממליצים
- השקעה מקצועית משתלמת
- לחצו כאן והפכו למטפלים מובילים!           [כפתור: אני רוצה להצטרף עכשיו !]
- 2. The CTA system
- 3. Offer and price block
- השקעה מקצועית משתלמת
- לחצו כאן והפכו למטפלים מובילים!
- השקעה מקצועית משתלמת
- לחצו כאן והפכו למטפלים מובילים!
- השקעה מקצועית משתלמת
- לחצו כאן והפכו למטפלים מובילים!
- מחיר התכנית
- לחצו כאן כדי להצטרף עכשיו
- ( מותנה בראיון קבלה)
- לחצו כאן והפכו את הקליניקה שלכם לבלתי ניתנת להחלפה!
- הטבות מיוחדות
- השגנו עבורכם 2 הטבות מיוחדות, שיעזרו לכם לקדם ולנהל את הקליניקה שלכם באופן מקצועי יותר, פשוט יותר ונוח יותר.
- השווי המלא של התוכנית:
- להשלים ₪
- ניתן לרכוש עכשיו את הקורס המלא במחירים מיוחדים:
- לחצו כאן ורכשו את הקורס ״מאסטר בדיקות מעבדה״ במחיר מיוחד
- מה מקבלים:
- השקעה מקצועית משתלמת
- 4. Proof blocks
- 5. Who-for, syllabus, includes, what-you-get, FAQ
- 6. Webinar registration page template (8 webinar pages + `/not-only-belly`)
- 7. Club / membership page template (`/join-club`, `/vip-club-2`, `/community`, `/discounts`)
- 8. What the 1027 pages do differently (`/bach-trauma`, `/bach-trauma-webinar`)

**Which build to copy:** a new course page → build A (section 1.1), the 2026 house template. A year-long
specialization → build C (1.3). A webinar registration page → the 2026 webinar build (section 6). A club page →
section 7. The Bach line or anything in the new register → the 1027 build (section 8). Build B (2025) is legacy:
half its pages are retired ("דף מבוטל") and it shows unfilled placeholders.

## 0. Read this first: five facts about the corpus that change how to copy it

1. **There are three builds, separated by date, not one.**

   | Build | Pages | `created` | Median words | CTA units per page |
   |---|---|---|---|---|
   | **A. 2026 long-form course page** (current) | 16: `/blood-urine`, `/bloodtype-applied`, `/cleansing` (workshop variant), `/fungus`, `/hands-nails`, `/healling-questioning`, `/herbs`, `/keto-next-2`, `/keto-next-together`, `/live-blood-type`, `/master-lab`, `/mind-journey`, `/natural_nutrition_basics`, `/supplements-applied`, `/symptoms-language`, `/trauma` | 2026-01-13 to 2026-05-14 | 1,512 (952–2,729) | 7 (7–10) |
   | **B. 2025 short course page** (legacy) | 16: `/aromatherapy-practical`, `/consciousness-journey`, `/diagnosis-hands-nails`, `/focusing`, `/healing-breaths`, `/healling-questioning-old`, `/holodynamics`, `/keto-next`, `/lab-master`, `/medicinal-fungus`, `/mind-journey-old`, `/national-trauma`, `/natural-nutrition-basics`, `/plants-for-thrapists`, `/practical-aromatherapy`, `/practical-orthomolecular` | 2025-04-07 to 2025-09-11 | 816 | 5 |
   | **C. Specialization (התמחות)** | 3: `/gastroenterology-specialization`, `/integrative-oncology`, `/womens-health-specialization` | 2026-01-19 to 2026-02-10 | 2,144 | 6–8 |
   | **X. Author 1027** | `/bach-trauma` (+ `/bach-trauma-webinar`) | 2026-09-29, 2026-10-18 | 1,880 | 5 buttons, 0 CTA headings |
   | Other one-offs | `/metabolic-approach-treating-breast-cancer` (השתלמות, 2026-01-02); `/anti-aging-biohacking`, `/vaccines` (recorded lecture, 2026-05); `/not-only-belly` (a webinar page filed under landing, 2026-07-06); `/digital-workshop-healing-breaths` (author 1, 2024-11-17, form page); `/קורס-פטריות-מרפא` (author 8, 2024-07-04, title «דף מבוטל») | | | |

   8 of the 16 B pages carry a retired title: «דף מבוטל» (`/lab-master`, `/medicinal-fungus`, `/plants-for-thrapists`, `/practical-orthomolecular`), «מבוטל» (`/national-trauma`), «עמוד לא לשימוש» (`/natural-nutrition-basics`), «ישן» (`/healling-questioning-old`, `/mind-journey-old`). Most B topics were rebuilt in A in 2026 (lab-master → master-lab, medicinal-fungus → fungus, plants-for-thrapists → herbs, practical-orthomolecular → supplements-applied, national-trauma → trauma, natural-nutrition-basics → natural_nutrition_basics, healling-questioning-old → healling-questioning, mind-journey-old → mind-journey). **Build A is the house template for a new course page; C for a year-long specialization; X is the newest direction.**

2. **Pages were built by cloning, and some cloned text was never replaced.** Do not read these as topic-specific evidence:
   - `/keto-next-2` and `/keto-next-together` open with the exact pain paragraph of `/mind-journey` («אתם פוגשים מטופלים עם **דפוסים חוזרים,** מצבי לחץ, חוסר יציבות רגשית...»), and `/keto-next-2`'s «## המסע שלכם להתפתחות» is identical to `/mind-journey`'s.
   - `/bloodtype-applied` and `/supplements-applied` syllabi reuse `/herbs` chapter texts («בפרק זה נצלול אל עולם הצמחים...») under supplement/blood-type chapter titles.
   - `/master-lab`'s «## למי הקורס מתאים:» lists mushroom audiences («- **לנטורופתים:** שרוצים לשלב פטריות מרפא...») copied from `/fungus` (6 paragraphs shared).
   - `/integrative-oncology`'s FAQ is identical to `/gastroenterology-specialization`'s (it still asks «האם צריך ניסיון קודם בטיפול בעיכול?»).
   - `/vaccines` still carries `/anti-aging-biohacking`'s paragraphs and its «למי ההרצאה מתאימה?» bullets.
   - `/fungus` syllabus has stray labels from `/healling-questioning` («הקשבה איכותית», «חקירה של תת המודע» repeated).
   - `/practical-aromatherapy` button «אני רוצה לשלוט בצמחי מרפא» (from `/plants-for-thrapists`).
   - `/lab-check-webinar` keeps an editor note in the audience list: «דבורי: זה נראה לי פחות מתאים. תערכי בבקשה.»
   For the skill: when two pages share a block, the earliest-created page is the source.

3. **The 2025 B template shows its own slot names as unfilled placeholders**: «## להשלים ₪» (12 pages), "## <שם הקורס>: להשלים משפט ערך" (6), «- להשלים בולטים, אחד לפחות» (syllabus bullets), «להשלים תקציר תועלות», «להשלים עוד תועלות», «**חסרה כותרת נא להשלים**», «## תלמידים ממליצים - יש המלצות וואצאפ?» (`/focusing`). These reveal the B slots: value summary, more benefits, at least one bullet per lesson, total value, closing value sentence.

4. **Prices are mostly invisible in the text.** The ₪ figure is rendered by JavaScript; the crawl keeps the tier label, the "₪" sign and the instalment line. Real numbers appear only on `/bach-trauma`, `/keto-next`, `/lab-master`, the `/cleansing` value lines, the `/lab-master` upsells, the `/symptoms-language` webinar offer and the club pages. Instalment lines are always visible and let you reconstruct the rules (section 3).

5. **Many proof blocks are media.** 21 of the testimonial blocks on build-A pages have a heading and no text (`/mind-journey`'s are named videos: «שלי בן שם- מסע התפתחות הנפש.mp4»); 11 of 16 A pages carry no testimonial text at all in the crawl. Treat «## בוגרים ממליצים» as a slot that is usually filled with screenshots or video (uncertain which). Similarly, on the 2026 webinar pages every CTA heading after the first has no captured button (likely an anchor to the form; uncertain).

---

## 1. Course landing page template

### 1.1 Canonical order: build A (16 pages, 2026)

The 7-rung CTA ladder is the spine; each content block sits between two rungs and the rung's wording echoes the block above it. **7 pages follow the ladder exactly** (`/blood-urine`, `/bloodtype-applied`, `/herbs`, `/master-lab`, `/natural_nutrition_basics`, `/supplements-applied`, `/trauma`); 6 more follow it with one or two extra or reworded rungs (`/fungus`, `/healling-questioning`, `/keto-next-2`, `/mind-journey` add «לחצו כאן והצטרפו לקורס חיוני»; `/hands-nails` and `/live-blood-type` reword rungs).

Skeleton (copy this order):

```
## <כותרת: שם הקורס או התוצאה>
## <כותרת משנה: משפט הבטחה ארוך, שרשרת תוצאות>
**מועדון המטפלים הישראלי ״טבע קלאב״** – הקהילה והאקדמיה שהכשירה וסייעה ללמעלה מ-15,000 מטפלים ושוחרי בריאות להטמיע ידע וכלים להשגת בריאות בשיטות טבעיות, חושפים אותך:
## <שם המוצר: קורס X / לקורס "X">
<משפט אחד: «הקורס ש...»>
## לחצו כאן והפכו למומחים ב<תחום>          [כפתור: אני רוצה להצטרף!]
<כאב: 90–140 מילים, שורות קצרות, בלי כותרת>
## <השיטה / למה זה עובד>                    (8/16)
## <X יאפשר לכם: / תוביל אתכם:>  8–9 בולטים
## <משפט מסכם כ-H2>                           (4/16)
## לחצו כאן והצטרפו עכשיו לקורס              [כפתור: אני רוצה לקבל את הידע הזה!]
## בוגרים ממליצים
## <שם המרצה> - המרצה והמומחית ל<תחום>
## לחצו כאן ולמדו מהמומחה/ית                 [כפתור: אני רוצה להצטרף עכשיו]
## מה כוללת התוכנית הייחודית:  5–8 תתי-כותרות מודגשות
## לחצו כאן והצטרפו לקורס מנצח               [כפתור: אני רוצה לקבל את כל הטוב הזה!]
## למי הקורס מתאים:  5–7 בולטים
## לחצו כאן ותהיו חלק מקבוצת מטפלים מובילה    [כפתור: אני רוצה להיות מטפל מוביל!]
## סילבוס הקורס
## לחצו כאן ושדרגו את הקליניקה שלכם           [כפתור: אני רוצה לשדרג את הטיפול שלי!]
## בוגרים ממליצים
## השקעה מקצועית משתלמת
### מחיר למצטרפים חדשים / כולל שנת חברות במועדון / ₪ / - או N ₪ ב-10 תשלומים
### במחיר הטבה / לחברי מועדון המטפלים / ₪ / - או N-60 ₪ ב-10 תשלומים
## לחצו כאן והפכו למטפלים מובילים!           [כפתור: אני רוצה להצטרף עכשיו !]
(סוף הדף)
```

Block by block:

| # | Block | Purpose | Words | Pages (of 16) | Real headings (exact) | How it ends |
|---|---|---|---|---|---|---|
| 1 | Title H2 | Name the course or the outcome | 2–25 | 16 | «## צמחי מרפא למטפלים שיטת 30 הצמחים» (`/herbs`); «## התשאול המרפא» (`/healling-questioning`); «## קורס מקיף לאבחון מתקדם» (`/master-lab`); «## תזונה לפי סוג דם: המפתח לתזונה מדויקת עבור המטופל שלך» (`/bloodtype-applied`); «## התוכנית היחידה מסוגה שתחזיר את הגוף שלך עשור אחורה, תוריד אותך במשקל, תחזיר לך את האנרגיה ותמנע הדרדרות בריאותית לפני התרופות והמחלות» (`/keto-next-together`) | Straight into the subtitle |
| 2 | Promise subtitle H2 | One long sentence chaining 2–4 outcomes for the therapist | 15–45 | 16 (5 pages add a second subtitle H2: `/hands-nails`, `/keto-next-2`, `/mind-journey`, `/symptoms-language`, `/live-blood-type`) | «## לדעת לבחור את התוספים הנכונים בצורה בטוחה ומדויקת, לשלב אותם בקליניקה בצורה יומיומית ושיטתית ולהעצים את האפקט הטיפולי והתוצאות של המטופלים שלך» (`/supplements-applied`); «## לקרוא בין השורות מה שרופאים לא רואים לקבל מפת דרכים ברורה על מצב המטופל ולהתחיל טיפול עם כיוון טיפולי ברור, מדויק ובטוח יותר» (`/blood-urine`); «## לדעת בדיוק מה עובר על המטופל שלך עוד לפני שהוא אמר מילה» (`/hands-nails`); «## הידע הקליני שגוגל לא יגלה לך» (`/keto-next-2`) | — |
| 3 | Club authority line | Borrow the institution's authority before the offer | ~25 | 16 (15 identical formula; `/cleansing` reworded) | «**מועדון המטפלים הישראלי ״טבע קלאב״** – הקהילה והאקדמיה שהכשירה וסייעה ללמעלה מ-15,000 מטפלים ושוחרי בריאות להטמיע ידע וכלים להשגת בריאות בשיטות טבעיות, חושפים אותך:» (12 A pages end «חושפים אותך:»; `/blood-urine`, `/fungus`, `/herbs` end "מזמינים אתכם לתוכנית ייחודית עם <שם המרצה>") | Colon, leads into the product name |
| 4 | Product name H2 + one-line definition | State the exact product and its single promise | 15–35 | 13 | «## קורס תוספי תזונה יישומי» + «הקורס שמעניק את היסודות שכל מטפל חייב להכיר, ומכניס אותך לעולם תוספי התזונה הפופולרי, ...» (`/supplements-applied`); '## לקורס «התשאול המרפא»' + «הקורס היחיד שמלמד איך להפוך את הפגישה הראשונה להזדמנות לבסס קשר חזק ואמון עם המטופל, ...» (`/healling-questioning`); «## קורס פטריות מרפא קליני» + «התוכנית היחידה בארץ שמלמדת את השיטה המקצועית של אמיר פרלמן – ...» (`/fungus`) | CTA 1 |
| — | Hero total (1–4) | | **78–105 words to CTA 1 (median ≈91)** | 16 | | |
| 5 | CTA 1 | | — | 16 | see section 2 | |
| 6 | Pain narrative | Put the reader in the moment of failure in the clinic | median ≈119 (90–143) | 13 (11 untitled; 2 headed) | Untitled opener `/herbs`: «אתם אחרי כל הלימודים, כל הצמחים, כל הידע, הרגע הכי מאתגר מגיע דווקא בקליניקה.»; `/blood-urine`: «בדיקות דם ושתן הם כלים מעולים שעומדים לרשותכם להשתמש בהם, / אבל האם אתם באמת יודעים להוציא מהם את המקסימום?»; headed: «## כשהמציאות משתנה, גם התפקיד שלנו כמטפלים משתנה» (`/trauma`), «## איך אפשר להגיד שאנחנו מטפלים הוליסטים בלי להבין את הדלק שהגוף עובד עליו?» (`/natural_nutrition_basics`). Missing in `/master-lab`, `/cleansing`; `/live-blood-type` uses «## קצת נתונים:» («השיטה מסייעת למעלה מ- 90% מהמיישמים אותה.») instead | Ends on the unsolved problem, no CTA. `/herbs`: «או מוותרים מראש ובוחרים מוצר מדף, גם כשברור שזה רחוק מלהיות טיפול אישי והוליסטי באמת.» |
| 7 | Method / mechanism | Introduce the course's own method as the fix | 130–400 | 8 | «## הפתרון שמאפשר למטפלים לשלוט בצמחי מרפא בצורה פרקטית,ממוקדת ומותאמת אישית» (`/herbs`); «## חמשת המרכיבים להצלחה טיפולית עם פטריות מרפא» (`/fungus`); «## לפצח את קוד הגוף והנפש: שלושת רובדי האבחון שיגלו לכם את שורש הבעיה» (`/hands-nails`, followed by three H2 layers); «## ככה זה עובד בגוף שלנו:» (`/symptoms-language`); «## לדעת להעמיק את התשאול - נקודת ההכרעה להצלחת הטיפול שלכם» (`/healling-questioning`); «## הסיפור שמאחורי שיטת סוג הדם» (`/bloodtype-applied`); «## הגישה הייחודית שלנו להבנת הנפש» (`/mind-journey`); «## למה התוכנית הזו שונה» (`/cleansing`) | Flows into the benefits list (or CTA 2) |
| 8 | Benefits list | Translate the method into outcomes for the therapist | median ≈160 (58–366); 8–9 bullets | 14 | «## כן אני רוצה להצטרף לקורס וללמוד את השיטה כי זה יאפשר לי:» (`/herbs`); «## כשתשלטו בעקרונות החשובים של תוספי תזונה זה יאפשר לכם:» (`/supplements-applied`); «## הצטרפות לקורס התשאול המרפא תוביל אותך:» (`/healling-questioning`); «## המענה המקצועי שמטפלים צריכים למציאות החדשה, שיאפשר לכם:» (`/trauma`); «## בקורס ייחודי זה תגלו איך:» (`/master-lab`); «## הצטרפות לקורס תעניק לכם:» (`/natural_nutrition_basics`); «## זה מה שיקרה אחרי שתצטרפו לקורס:» (`/mind-journey`) | Optional H2 pull-line, then CTA 2 |
| 9 | Pull-line H2 (optional) | One-sentence motto before the CTA | 5–25 | 4 | «## שיטה אחת. פחות צמחים. יותר תוצאות!» (`/herbs`); «## התשאול המרפא משנה את התודעה של המטופל - כך הריפוי מתחיל כבר בפגישה הראשונה.» (`/healling-questioning`); '## "העתיד של הטיפול בפטריות מרפא - מתחיל כאן ואתם יכולים להיות מובילים בו״' (`/fungus`); "## התזונה היא הבסיס לכל תהליך ריפוי. זה הזמן להשלים את הידע החסר ולהפוך למטפלים שלמים יותר, שיודעים להכווין את המטופל גם בצלחת." (`/natural_nutrition_basics`) | CTA 2 |
| 10 | Testimonials #1 | Social proof before the expert | media slot (text only on `/herbs`, `/bloodtype-applied`, `/natural_nutrition_basics`) | 13 directly before the lecturer bio | «## בוגרים ממליצים» | Lecturer bio |
| 11 | Lecturer bio | Authority of the person | median ≈93 (28–316) | 16 | «## ליליה גולובטי - המרצה והמומחית לצמחי מרפא» (`/herbs`); «## דבורי גתי יוסף - המנחה שמביאה את התשאול המרפא לקליניקה» (`/healling-questioning`); «## מרצה הקורס שלכם: שרון צור» (`/blood-urine`); «## מי שמוביל אתכם בעולם תוספי התזונה: שרון צור» (`/supplements-applied`); «## המומחיות שמאחורי הקורס - המרצות שלכם» (`/trauma`, three name H2s below) | CTA 3 "...ולמדו מהמומחה/ית" (15/16) |
| 12 | What the program includes | Make the package concrete: format, access, support, materials, certificate | median ≈330 (227–677) | 16 | «## מה כוללת התוכנית הייחודית:» (`/herbs`); «## קורס עומק בפענוח בדיקות דם ושתן - ידע, פרקטיקה ותמיכה מקצועית:» (`/blood-urine`); «## כל מה שתקבלו כדי לשלוט בשיטת תזונה לפי סוג הדם:» (`/bloodtype-applied`); «## התשאול המרפא - ממה בנויה התוכנית:» (`/healling-questioning`); «## ממה מורכב הקורס?» (`/trauma`); «## איך מתנהל הקורס?» (`/master-lab`) | CTA 4 «לחצו כאן והצטרפו לקורס מנצח» (15/16) |
| 13 | Who it is for | Self-identification | median ≈109 (33–158) | 16 | «## למי הקורס מתאים:» (7 pages); «## למי התכנית מתאימה:» (`/herbs`); «## למי הקורס הזה מתאים?» (`/supplements-applied`); «## מי יכול להפיק את המקסימום מהקורס?» (`/blood-urine`); «## למי מתאים להצטרף לתוכנית:» (`/symptoms-language`) | CTA 5 «לחצו כאן ותהיו חלק מקבוצת מטפלים מובילה» (14/16) |
| 14 | FAQ (rare in A) | | 144–287 | 2 (`/bloodtype-applied` between who and syllabus; `/cleansing` after price) | «## שאלות ותשובות» | |
| 15 | Syllabus | Proof of depth | median ≈281 (108–614) | 14 (not `/cleansing`, `/keto-next-together`) | «## סילבוס הקורס»; «## סילבוס התכנית» (`/herbs`); «## סילבוס התכנים הדיגיטליים» (`/supplements-applied`, `/bloodtype-applied`); «## סילבוס - המסלול המקצועי ללימוד בדיקות דם ושתן» (`/blood-urine`); «## מבנה הקורס - כל המפגשים, הכלים והתרגולים» (`/trauma`) | CTA 6 «לחצו כאן ושדרגו את הקליניקה שלכם» (13/16) |
| 16 | Testimonials #2 | Last proof right before the price | media slot | 14 (12 as «## בוגרים ממליצים»; `/mind-journey` a named testimonial H2; `/symptoms-language` text) | «## בוגרים ממליצים» | Price. `/natural_nutrition_basics` uses a recap paragraph instead: «אם אתם מרגישים שחסר לכם “החלק השני” של הטיפול, ... **הקורס הזה נבנה בדיוק בשבילכם.**» |
| 17 | Price | | ≈13 words of labels | 15 (not `/cleansing`) | «## השקעה מקצועית משתלמת» | Final CTA |
| 18 | Final CTA | | — | 15 | «## לחצו כאן והפכו למטפלים מובילים!» (13) / «## לחצו כאן והצטרפו!» (2) + «[כפתור: אני רוצה להצטרף עכשיו !]» | **Nothing after the final button on 14/16 pages** (0 words). No footer copy, no P.S. |

### 1.2 Variant: build B, the 2025 short page (16 pages, median 816 words)

Fixed order, almost all slots shared verbatim:

1. "## <שם הקורס>" + "## <תת-כותרת קצרה>" + intro: «**מועדון המטפלים הישראלי ״טבע קלאב״** / הקהילה והאקדמיה שהכשירה וסייעה ללמעלה מ-15,000 מטפלים ושוחרי בריאות להטמיע ידע וכלים להשגת בריאות בשיטות טבעיות, מזמין אתכם לקורס ייחודי מסוגו, / **עם המומחית ד״ר שירה קליין:**» (`/focusing`; this «מזמין אתכם לקורס ייחודי מסוגו,» formula is on 15 pages). 48–143 words to CTA 1.
2. CTA 1 "## לחצו כאן והפכו למומחים ב<תחום>" + "[כפתור: אני רוצה לשלוט ב<תחום>]" or «[כפתור: אני רוצה לרכוש כלים ל...]» (15/16).
3. Benefits: «## מה תקבלו בקורס ייחודי זה?» (10 pages; variants «## מה סדנה ייחודית זו תאפשר לכם?», «## בקורס ייחודי זה תגלו איך:», «## בתכנית ייחודית זו תגלו איך:»). 9-ish bullets with bold fragments (`/focusing`: «- יכולת **הקשבה לקול הפנימי,** שלנו ושל המטופלים.»).
4. Institution block, two H2s (15/16): "## TEVA CLUB - ביה"ס ללימודי המשך ברפואה משלימה" / "## מזמין אותך לקורס מרתק עם <מרצה>, המיועד למטפלים ברפואה משלימה, המעוניינים להרחיב את ארגז הכלים הטיפולי שלהם ולספק פתרונות מדויקים יותר למטופליהם."
5. CTA 2 «## לחצו כאן וגלו את המידע החשוב שכל מטפל צריך לדעת» + «[כפתור: הבנתי את העניין ואני ממש רוצה את הקורס]» (14/16; `/keto-next` «...שגוגל לא מגלה לכם», `/lab-master` «...שלא בטוח שהרופא יתן לכם»).
6. Optional «## למי מיועד הקורס?» (4/16, 3–33 words).
7. «## איך מתנהל הקורס?» / «## איך מתנהלת הסדנה?» (16/16, ≈94 words of boilerplate bullets: «בקורס הייחודי שלנו תקבלו **חוויה לימודית מקיפה ועוצמתית**...», "תיהנו מגישה ל-N שיעורים דיגיטליים, ... למשך 6 חודשים לפחות. חברי מועדון המטפלים נהנים **מגישה בלתי מוגבלת בזמן.**", WhatsApp group, «מצגות להורדה, פרוטוקולים טיפוליים מפורטים ונוסח מוכן לפנייה לרופא», «בסיום הקורס תעברו מבחן מסכם ותקבלו **תעודה** רשמית...»).
8. Syllabus «## הנושאים הנלמדים בקורס» (10) or «## סילבוס הקורס» — lesson-numbered (section 5).
9. Price lead-in, heading only, no button (15/16): «## לחצו כאן והפכו את הקליניקה שלכם לבלתי ניתנת להחלפה!» + one first-person line "הגיע הזמן לשדרג את היכולות שלי עם מומחיות ב<תחום>".
10. (Bonuses, `/lab-master` only: «## הטבות מיוחדות».)
11. Value anchor + three tiers (section 3).
12. Purchase CTA "## לחצו כאן ורכשו את הקורס ״<שם>״ במחיר מיוחד" + "[כפתור: אני רוצה לרכוש את הקורס ״<שם>״]".
13. Lecturer "## אודות המרצה: <שם>" (11–106 words) — **after the price**, unlike A.
14. «## בוגרים ממליצים» ending with the two-line pitch quoted as a testimonial: «> בוא להיות בין המטפלים שיודעים בדיוק איך לרתום את הלא מודע של המטופלים שלהם לריפוי, / > לחסוך זמן יקר ולהעניק למטופל את המענה המקצועי הכי טוב שיש.» (`/focusing`; the «להיות בין המטפלים» line is on all 16 B pages, `/trauma` and both 2025 webinars).
15. Closing tagline H2 "## <שם הקורס>: <משפט ערך>" («## התמקדות: להקשיב לחוכמת הלא מודע»).
16. Final CTA «## לחצו כאן והתקדמו לדור הבא של הטיפול» + «[כפתור: קדימה, קחו אותי להרשמה לקורס]» (14/16), then one line: "לאחר הרשמתך, תיפתח לך הרשאה לצפיה בקורס ״<שם>״." (16/16).

Note `/consciousness-journey` is a hybrid: B layout with the A price block (tiers «כולל שנת חברות במועדון» / «לחברי מועדון המטפלים» with «- או 239 ₪» / «- או 179 ₪ ב-10 תשלומים»).

### 1.3 Variant: build C, the specialization page (3 pages)

Longer, price shown **twice**, admission framing, FAQ. Order on `/gastroenterology-specialization` and `/integrative-oncology` (identical skeleton):

1. Hero in 3 H2s: «## המערכת שהכל מתחיל ממנה:» / «## מערכת העיכול» / «## מטפלים רבים מחמיצים את ההשפעה שלה על כל מערכות הגוף. ...»; club line ending «מזמין אתכם להתמחות ייחודית מסוגה:»; «## התמחות מערכת העיכול» + one sentence.
2. CTA 1 «## לחצו כאן והפכו למומחים במערכת העיכול» + «## ( מותנה בראיון קבלה)» + «[כפתור: אני רוצה להצטרף!]» (the admission line sits under all 7 CTA headings on gastro only).
3. Pain (85–112 words, untitled).
4. Benefits «## זה מה שהתמחות מערכת העיכול תעניק לכם:» — bold lead + colon, explanation on the next line («- **תדעו לטפל מהשורש באמת:**»).
5. CTA 2 «## לחצו כאן והעשירו את יכולות הטיפול שלכם» + «[כפתור: אני רוצה להוביל מטופלים לתוצאות!]».
6. Includes «## מה קורה כשאתם מצטרפים להתמחות:» (481–769 words; stages, e.g. `/womens-health-specialization` «**שלב 1 – מתחילים עם גישה מיידית לאקדמיה הדיגיטלית**» … «**שלב 5 – סיום התמחות, תעודה ומיתוג מקצועי (בתוספת תשלום)**»).
7. CTA 3 «## לחצו כאן והצטרפו עכשיו» + «[כפתור: צרפו אותי עכשיו להתמחות!]».
8. **Price #1** «## מחיר התכנית» (with instalments).
9. CTA 4 «## לחצו כאן כדי להצטרף עכשיו» + «[כפתור: אני רוצה לקחת את הקליניקה שלי לרמה הבאה!]».
10. Syllabus «## כאן מתחיל עומק ההתמחות: סילבוס» / «## סילבוס ההתמחות שמוביל אתכם לשליטה בטיפול אינטגרטיבי בסרטן».
11. CTA 5 «## זה הזמן לקבל את כל הידע החשוב הזה!» + «[כפתור: נשמע מקיף ומדויק, צרפו אותי עכשיו]».
12. Testimonials «## מטפלים אחרים משתפים» (3/3, media).
13. Lecturers «## המומחיות שמלוות אתכם בדרך» / «## המומחים שילוו אתכם במסע השליחות שלכם» + one H2 per name.
14. CTA 6 «## לחצו כאן והצטרפו להתמחות מנצחת» + «[כפתור: אני רוצה להיות חלק מההתמחות]».
15. Social-proof/urgency H2 (3/3): «## אל תפספסו את ההזדמנות, הצטרפו עכשיו למאות מטפלים שכבר התחילו את השינוי אצלם בקליניקה והשתלבו בתחום עם ביקוש גבוה ביותר ברפואה משלימה!»
16. Who «## למי מיועדת ההתמחות במערכת העיכול:» (128–222 words).
17. CTA 7 «## מתאים לכם? לחצו כאן!» + «[כפתור: לי זה מתאים]».
18. FAQ «## שאלות ותשובות:» (8 questions, 388 words).
19. **Price #2** «## מחיר התכנית» (tiers only, no instalment lines, 3/3).
20. Final CTA «## לחצו כאן והצטרפו לתכנית» + «[כפתור: אני רוצה להוביל!]» (3/3).

`/womens-health-specialization` is the short C (1,319 words): no FAQ, lecturer before price #1, «## הכלים והידע מההתמחות שיעצימו אתכם כמטפלים מובילים בבריאות האישה:» in place of a syllabus.

### 1.4 Other course-page variants

- **Workshop with value stack** (`/cleansing`, 1,270 words, 9 CTAs): logistics H2 high in the hero («## תאריך הפתיחה: יום שני | 01.06.2026 | 20:00 | בזום» then button at 101 words), «## מה תקבלו בתהליך הזה:», «## הסדנה מתאימה במיוחד ל…», «## כך נראה המסלול שלכם בתוך התוכנית», a bonus stack with per-item value, 4 short facilitator bios, «## כל מה שאתם מקבלים בתוכנית» checklist, totals, webinar-participant price, FAQ, then a closing H3 «### **זה הזמן להצטרף ל־ניקוי רעלים לכל החיים**» + «[כפתור: שריינו לי מקום בסדנה]» + «## מספר המקומות מוגבל | ההטבה הנוכחית מוגבלת בזמן».
- **Consumer workshop** (`/live-blood-type`): A ladder with workshop wording, plus a cross-sell to the therapist course after the syllabus: «מטפלים שרוצים להכשיר עצמם לקבלת תעודה, ... למידע ורישום לקורס תזונה לפי סוג דם יישומי >> לחצו כאן!».
- **השתלמות** (`/metabolic-approach-treating-breast-cancer`): eyebrow H2 «## השתלמות למטפלים ברפואה משלימה בלבד!», product H2s ("## Metabolic Prescription" / «## גישה מטבולית מותאמת אישית בסרטן» / «## 4 מפגשי לייב שמגלים את מה שמטפלים רבים עדיין לא מכירים»), price twice, both «## למי ההשתלמות מתאימה?» and «## למי ההשתלמות לא מתאימה?», FAQ titled «## מה ההתלבטות שלך?», scarcity line «**המקומות נתפסים במהירות , מהרו לשריין את מקומכם…**».
- **Recorded lecture** (`/anti-aging-biohacking`, `/vaccines`, ~400–500 words): the webinar page with date removed and "וובינר/הדרכה" swapped for «הרצאה»; CTAs «## לחצו כאן וצפו בהרצאה» + «[כפתור: כן, אני רוצה לצפות בהרצאה]» → «## לחצו כאן והצטרפו להרצאה» + «[כפתור: כן, אני רוצה לקבל את הידע שבהרצאה]» → «## לחצו כאן והצטרפו להרצאה» + «[כפתור: כן, אני רוצה להקשיב להרצאה]» → «## לחצו כאן וצפו בהרצאה» (last, heading only). Sections: what you'll discover, who, "## אודות המנחה: <שם>", «## פרטי ההרצאה».

---

## 2. The CTA system

### 2.1 Volume
- 249 headings containing «לחצו כאן» and 244 buttons across the 54 landing/webinar/club pages.
- Per page: A median 7 CTA units, every one = heading + button (range 7–10). B: 5 units, 4 with a button (the price lead-in is heading-only). C: 8, 8, 6. `/bach-trauma`: 5 buttons, 0 CTA headings. 2026 webinars: 3–5 units, only the first has a captured button. Recorded lectures: 4.

### 2.2 Spacing (words of page text between consecutive CTA units)
- First CTA: A at 78–105 words (median ≈91); B 48–143; C 93–103; `/bach-trauma` 39; 2026 webinars 33–98.
- Gaps: **A median 199 words** (mean 237, min 37, max 706); B median 160 (45–786); C median 290 (32–791); `/bach-trauma` median 337 (156–511).
- The last gap (price → final CTA) is the shortest: 36–39 words on 9 A pages, because the price block is the only content between the pre-price testimonial slot and the final rung.
- A pages end on the final button (tail 0 words on 14/16). B pages end with one access line after the button. `/bach-trauma` has ≈500 words after its last button (gift, price, FAQ, testimonials, closing line) and no button after the price.

### 2.3 Heading formula
`## לחצו כאן ו<ציווי רבים> <מושא>` — verbs across all pages: והפכו 63, והצטרפו 62, והתקדמו 17, וגלו 17, ורכשו 15, ולמדו 15, ותהיו 14, ושדרגו 13, כדי להצטרף 4, וצפו 4, והרשמו 4, והעשירו 4, וקבלו 3, והתחילו 3, והכירו 2, ותהנו 1, ונצלו 1, ובחרו 1, ובואו 1.

Exceptions that keep the "click" idea: «## מתאים לכם? לחצו כאן!» (`/gastroenterology-specialization`, `/integrative-oncology`), «## מתאים לכם? לחצו כאן והרשמו!» (`/symptoms-language-webinar`), «## זה הזמן לקבל את כל הידע החשוב הזה!» (C), «## אני רוצה להכיר את השיטה!» (`/hands-nails`), «## זו לא עוד דיאטה – זו גישה טיפולית מהפכנית! לחצו כאן כדי להרשם» (`/keto-webinar`), and scarcity-as-heading on `/webinar-cleansing`: «## ההדרכה ללא עלות, אך מספר המקומות מוגבל הרשמו עכשיו ושריינו מקום:».

**The heading echoes the block above it** (build A):

| Block above | CTA heading | Button |
|---|---|---|
| Hero | "לחצו כאן והפכו למומחים ב<תחום>" (32 landing pages) | «אני רוצה להצטרף!» (first button on 18 landing pages) |
| Pain + benefits | «לחצו כאן והצטרפו עכשיו לקורס» (11) | «אני רוצה לקבל את הידע הזה!» (6) / topic verb («אני רוצה לדעת לפענח!», «אני רוצה להיות חלק מהשליחות!») |
| Method (extra rung, 5 pages) | «לחצו כאן והצטרפו לקורס חיוני» | "אני רוצה ללמוד על <תחום>" |
| Lecturer | «לחצו כאן ולמדו מהמומחה» (7) / «מהמומחית» (6) / «מהמומחים» / «מהמומחיות» | «אני רוצה להצטרף עכשיו» (13) |
| Includes | «לחצו כאן והצטרפו לקורס מנצח» (13) / «לסדנה מנצחת» (2) | «אני רוצה לקבל את כל הטוב הזה!» (13) |
| Who | «לחצו כאן ותהיו חלק מקבוצת מטפלים מובילה» (14) | «אני רוצה להיות מטפל מוביל!» (14) |
| Syllabus | «לחצו כאן ושדרגו את הקליניקה שלכם» (13) | «אני רוצה לשדרג את הטיפול שלי!» (8) / «הקורס הזה לגמרי בשבילי!» (3) / «נשמע מדהים! אני בפנים» |
| Price | «לחצו כאן והפכו למטפלים מובילים!» (13) | «אני רוצה להצטרף עכשיו !» (15, with a space before "!") |

### 2.4 Button formula
- Reader's first person: 230 of 244 buttons (94%) contain «אני / לי / אותי / שלי». 162 start «אני רוצה», 12 start «כן, אני רוצה» (only on webinar and recorded-lecture pages). 120 end with "!".
- Other first-person shapes: request addressed to the academy («צרפו אותי עכשיו להתמחות!», «קדימה, קחו אותי להרשמה לקורס», «זה מתאים לי, תרשמו אותי!», «שריינו לי מקום בסדנה»); reaction + commitment («נשמע מדהים! אני בפנים», «נשמע מקיף ומדויק, צרפו אותי עכשיו», «מטורף! אני רוצה להצטרף להתמחות!», «זה בול בשבילי, אני בפנים!», «הקורס הזה לגמרי בשבילי!», «לי זה מתאים»); purchase verb after the price in B («אני רוצה לרכוש את הקורס ״התמקדות״»).
- "<פעולה> >> לחצו כאן!" appears only on `/webinar-cleansing` (3 buttons) and `/join-club` («להרשמה למועדון >> לחצו כאן»), both inherited from the Rav Messer pages.

### 2.5 How the wording moves down the page
- **Early**: topic-specific heading ("הפכו למומחים ב<תחום>"), the shortest generic button («אני רוצה להצטרף!»). In B the first button names mastery: "אני רוצה לשלוט ב<תחום>" / "אני רוצה לרכוש כלים להבנת ה<תחום>".
- **Middle**: generic headings that mirror the section (expert, winning course, leading group, upgrade clinic) and buttons that state a desire or an identity («לקבל את הידע הזה», «לקבל את כל הטוב הזה», «להיות מטפל מוביל», «לשדרג את הטיפול שלי»); after the syllabus/who, buttons turn into reactions («הקורס הזה לגמרי בשבילי!», «לי זה מתאים»).
- **Late**: the identity heading («הפכו למטפלים מובילים!», B: «התקדמו לדור הבא של הטיפול») and urgency in the button («עכשיו», «קדימה»).

### 2.6 Real sequences

`/herbs` (A, 2,012 words; word position of each CTA):
```
  91  ## לחצו כאן והפכו למומחים בצמחי מרפא            [אני רוצה להצטרף!]
 601  ## לחצו כאן והצטרפו עכשיו לקורס                  [אני רוצה לקבל את הידע הזה!]
 901  ## לחצו כאן ולמדו מהמומחית                       [אני רוצה להצטרף עכשיו]
1253  ## לחצו כאן והצטרפו לקורס מנצח                   [אני רוצה לקבל את כל הטוב הזה!]
1398  ## לחצו כאן ותהיו חלק מקבוצת מטפלים מובילה       [אני רוצה להיות מטפל מוביל!]
1907  ## לחצו כאן ושדרגו את הקליניקה שלכם              [אני רוצה לשדרג את הטיפול שלי!]
2007  ## לחצו כאן והפכו למטפלים מובילים!               [אני רוצה להצטרף עכשיו !]
```

`/focusing` (B, 726 words):
```
  48  ## לחצו כאן והפכו למומחים בהתמקדות                       [אני רוצה לשלוט בהתמקדות]
 176  ## לחצו כאן וגלו את המידע החשוב שכל מטפל צריך לדעת         [הבנתי את העניין ואני ממש רוצה את הקורס]
 398  ## לחצו כאן והפכו את הקליניקה שלכם לבלתי ניתנת להחלפה!     (no button; «הגיע הזמן לשדרג את היכולות שלי עם מומחיות בהתמקדות»)
 457  ## לחצו כאן ורכשו את הקורס ״התמקדות״ במחיר מיוחד            [אני רוצה לרכוש את הקורס ״התמקדות״]
 711  ## לחצו כאן והתקדמו לדור הבא של הטיפול                     [קדימה, קחו אותי להרשמה לקורס]
```

`/gastroenterology-specialization` (C, 2,144 words; each heading followed by «## ( מותנה בראיון קבלה)»):
```
  93  ## לחצו כאן והפכו למומחים במערכת העיכול     [אני רוצה להצטרף!]
 389  ## לחצו כאן והעשירו את יכולות הטיפול שלכם   [אני רוצה להוביל מטופלים לתוצאות!]
 897  ## לחצו כאן והצטרפו עכשיו                   [צרפו אותי עכשיו להתמחות!]
      ## מחיר התכנית
 947  ## לחצו כאן כדי להצטרף עכשיו                [אני רוצה לקחת את הקליניקה שלי לרמה הבאה!]
1381  ## זה הזמן לקבל את כל הידע החשוב הזה!       [נשמע מקיף ומדויק, צרפו אותי עכשיו]
1589  ## לחצו כאן והצטרפו להתמחות מנצחת           [אני רוצה להיות חלק מההתמחות]
1760  ## מתאים לכם? לחצו כאן!                     [לי זה מתאים]
      ## מחיר התכנית
2136  ## לחצו כאן והצטרפו לתכנית                  [אני רוצה להוביל!]
```

`/bach-trauma` (1027, 1,880 words, buttons only): 39 «אני רוצה להצטרף לקורס!» → 518 «אני רוצה להצטרף!» → 1029 «אני רוצה להצטרף!» → 1224 «אני רוצה להצטרף לקורס!» → 1380 «אני רוצה ללמוד עם קרן» → (price, FAQ, testimonials, closing H3; no further button).

---

## 3. Offer and price block

### 3.1 Position
- A: once, as the second-last element, after testimonials #2 and before the final CTA (15/16).
- B: once, in the middle (after the syllabus), followed by lecturer, testimonials, tagline and final CTA.
- C: twice (after "includes", and again after the FAQ).
- `/metabolic-approach-treating-breast-cancer`: twice. `/bach-trauma`: once, after «## מה מקבלים:», followed by FAQ.

### 3.2 The builds, quoted in full

**A, two tiers** (`/herbs`, identical labels on 12 A pages):
```
## השקעה מקצועית משתלמת
### מחיר למצטרפים חדשים
כולל שנת חברות במועדון
₪
- או 210 ₪ ב-10 תשלומים
### במחיר הטבה
לחברי מועדון המטפלים
₪
- או 150 ₪ ב-10 תשלומים
## לחצו כאן והפכו למטפלים מובילים!
[כפתור: אני רוצה להצטרף עכשיו !]
```
Same with a badge (`/master-lab`): «- או 216 ₪ ב-10 תשלומים» / «- או 156 ₪ ב-10 תשלומים» / «הכי משתלם».

**A, full price vs member** (`/natural_nutrition_basics`; also `/metabolic-approach-treating-breast-cancer` ×2):
```
## השקעה מקצועית משתלמת
### במחיר רגיל
מלא
₪
### במחיר הטבה
לחברי מועדון המטפלים
₪
- או 240 ₪ ב-10 תשלומים
הכי משתלם
## לחצו כאן והפכו למטפלים מובילים!
[כפתור: אני רוצה להצטרף עכשיו !]
```

**A, four tiers with a first-N deal** (`/symptoms-language`):
```
## השקעה מקצועית משתלמת
### במחיר רגיל
מלא
₪
### במחיר חברות שנתית
במועדון + רישום לקורס
₪
### במחיר רגיל
לחברי מועדון המטפלים
₪
### במחיר מבצע ל-20 נרשמים ראשונים
חברי מועדון המטפלים
₪
## לחצו כאן והפכו למטפלים מובילים!
[כפתור: אני רוצה להצטרף עכשיו !]
```

**C, with a webinar-participant tier** (`/gastroenterology-specialization`, price #1):
```
## מחיר התכנית
### מחיר רגיל לחברי
מועדון המטפלים
₪
- או 395 ₪ ב-10 תשלומים
### מחיר מבצע למצטרפים חדשים
כולל שנת חברות במועדון
₪
- או 390 ₪ ב-10 תשלומים
### מחיר מבצע
לחברי מועדון משתתפי וובינר
₪
- או 330 ₪ ב-10 תשלומים
## לחצו כאן כדי להצטרף עכשיו
## ( מותנה בראיון קבלה)
[כפתור: אני רוצה לקחת את הקליניקה שלי לרמה הבאה!]
```
`/integrative-oncology` price #2 adds a mission close between price and CTA: «כאשר תשנו את החיים של המטופלים שלכם – החיים שלכם ישתנו. / **הצטרפו עכשיו למסלול שמתמחה בטיפול בסרטן –** / **היו חלק משליחות עצומה והובילו שינוי משמעותי בחיי חולים ומשפחותיהם בארץ.**»

**B, value anchor + three tiers** (`/lab-master`, numbers visible):
```
## לחצו כאן והפכו את הקליניקה שלכם לבלתי ניתנת להחלפה!
הגיע הזמן לשדרג את היכולות שלי עם מומחיות בפענוח בדיקות מעבדה
## הטבות מיוחדות
## השגנו עבורכם 2 הטבות מיוחדות, שיעזרו לכם לקדם ולנהל את הקליניקה שלכם באופן מקצועי יותר, פשוט יותר ונוח יותר.
... שווי ההטבה: 589 ₪ ... שווי ההטבה: 814 ₪
## השווי המלא של התוכנית:
## להשלים ₪
## ניתן לרכוש עכשיו את הקורס המלא במחירים מיוחדים:
### מחיר מיוחד
למטפלים אורחים
₪
2,997
### מחיר מיוחד למצטרפים
חדשים למועדון המטפלים
₪
2,097
פופולרי
### מחיר מיוחד
לחברי מועדון המטפלים
₪
1,497
## לחצו כאן ורכשו את הקורס ״מאסטר בדיקות מעבדה״ במחיר מיוחד
[כפתור: אני רוצה לרכוש את הקורס ״מאסטר בדיקות מעבדה״]
```
(`/keto-next` fills the anchor: «## השווי המלא של התכנית:» / «## 1,240 ₪ בלבד!» with tiers «להשלים» / 1,840 / 1,240. `/focusing` and `/practical-orthomolecular` word the anchor «## השווי המלא של התכנית, כולל ההטבות:» / «## ניתן לרכוש עכשיו את הקורס המלא, כולל מפגשי הבונוס, במחירים מיוחדים:».)

**1027, early bird with struck anchors** (`/bach-trauma`):
```
## מה מקבלים:
**תעודת הסמכה בפרחי באך,**
מוכרת לצורך ביטוח אחריות מקצועית
(מותנה בעמידה בדרישות הקורס והסטאז').
**במתנה:**
הקורס המוקלט
“התמודדות עם הטראומה הלאומית של המלחמה”,
בשווי
2,070 ₪.
## השקעה מקצועית משתלמת
### רישום מוקדם לקורס המלא (28 מפגשים) עד לתאריך 30.11.2026
### מחיר לחברי
מועדון המטפלים
₪7980
₪
6,980
- או 698 ₪ ב-10 תשלומים
### מחיר מבצע למצטרפים חדשים
כולל שנת חברות במועדון
₪8550
₪
7,580
- או 758 ₪ ב-10 תשלומים
### מחיר
מלא
₪
9,980
- לחלוקה לתשלומים צרו קשר
**שנת חברות בטבע קלאב** כוללת את כל פעילויות המועדון, מפגשי זום חודשיים לקידום הקליניקה, תמיכת עמיתים וההטבות לחברים.
```

**Workshop value stack** (`/cleansing`): bonuses each with «**שווי: 240 ₪**», «**שווי: 300 ₪**» …, a checklist «## כל מה שאתם מקבלים בתוכנית», then «## סך שווי ההטבות ומפגשי הבונוס: 1,160 ₪» / «## שווי כולל של התוכנית וההטבות: 2,140 ₪» / «## ועכשיו, הטבה ייחודית למשתתפי הוובינר ולזמן מוגבל:» / «### מחיר לחברי מועדון המטפלים וקהילת הבריאות של 'טבע קלאב'» … «- בלבד» / «### מחיר» / «לאורחים» … «- בלבד» / «## לחצו כאן ונצלו את המחיר המיוחד» + «[כפתור: אני מצטרף/ת עכשיו במחיר המיוחד!]».

### 3.3 The membership rule (derived from the instalment lines)
The "new joiner" tier is always the (best) member tier plus one year of membership at 600 ₪: per-instalment gaps of 60 ₪ × 10 (`/herbs` 210/150, `/blood-urine` 207/147, `/bloodtype-applied` 513/453, `/fungus` 326/266, `/hands-nails` 215/155, `/keto-next-together` 146/86, `/live-blood-type` 158/98, `/master-lab` 216/156, `/womens-health-specialization` 455/395, `/consciousness-journey` 239/179; on `/gastroenterology-specialization` the gap 390/330 is against the webinar-participant member tier, while the regular member tier is 395) or 50 ₪ × 12 (`/supplements-applied` 295/245, `/integrative-oncology` 670/620); full prices `/bach-trauma` 7,580/6,980, `/lab-master` 2,097/1,497, `/keto-next` 1,840/1,240. This matches "✓ מסלול רגיל - 50 ש"ח לחודש." on `/join-club`. So the offer is really "become a member and the course costs less"; the label «כולל שנת חברות במועדון» is the upsell, and «במחיר הטבה / לחברי מועדון המטפלים» is the member anchor.

### 3.4 Other offer mechanics
- Instalments: "- או N ₪ ב-10 תשלומים" (17 landing pages), «ב-12 תשלומים» (`/supplements-applied`, `/integrative-oncology`); «- לחלוקה לתשלומים צרו קשר» (`/bach-trauma` full price).
- Badges: «פופולרי» on the new-joiner tier (15 B pages); «הכי משתלם» on the member tier (`/master-lab`, `/natural_nutrition_basics`, `/metabolic-approach-treating-breast-cancer` ×2).
- Deadlines and limits: «### רישום מוקדם לקורס המלא (28 מפגשים) עד לתאריך 30.11.2026» (`/bach-trauma`); «### במחיר מבצע ל-20 נרשמים ראשונים» and «## הצעה מיוחדת למשתתפי הוובינר – עד סוף מרץ:» … «ההטבה בתוקף עד סוף מרץ בלבד.» (`/symptoms-language`); «## ועכשיו, הטבה ייחודית למשתתפי הוובינר ולזמן מוגבל:» and «## מספר המקומות מוגבל | ההטבה הנוכחית מוגבלת בזמן» (`/cleansing`); «**המקומות נתפסים במהירות , מהרו לשריין את מקומכם…**» (`/metabolic-approach-treating-breast-cancer`). Most A pages have no deadline at all.
- Webinar-participant pricing is the funnel's hand-off: tier «לחברי מועדון משתתפי וובינר» (`/gastroenterology-specialization`), «הטבה ייחודית למשתתפי הוובינר» (`/cleansing`), «הצעה מיוחדת למשתתפי הוובינר» (`/symptoms-language`).
- Bonuses/gifts: `/lab-master` «## הטבות מיוחדות» (two club perks with «שווי ההטבה»), `/cleansing` bonus stack, `/bach-trauma` «**במתנה:**» recorded course «בשווי 2,070 ₪».
- Cross-sell after the main offer: `/lab-master` «## קורסים במחירי מבצע» / "## מטפלים שהתעניינו בקורס «מאסטר בדיקות מעבדה», התעניינו גם בקורסים האלה, ..." with "## מחיר מבצע: 997 ₪" / "## מחיר רגיל : 1,470 ₪" ×3; `/symptoms-language` three foundation courses «מחיר מיוחד: **945 ₪** במקום ~~1,790 ₪.~~».
- Guarantee: **none on any page** (no refund or money-back wording in landing, webinar or club). The only risk reducer is in an FAQ: «ניתן להשתתף במפגש הראשון בלבד במחיר סמלי.» (`/metabolic-approach-treating-breast-cancer`). C FAQs reduce risk by flexibility instead («אין בעיה – שנת הלימוד נשמרת לזכותך.», «תוכלו להשלים את ההכנה, לגשת שוב למבחן ...»).

---

## 4. Proof blocks

### 4.1 Testimonials
- Heading forms (counts of occurrences): «## בוגרים ממליצים» 42 (+3 «## בוגרים ממליצים :» on `/bach-trauma`), «## מטפלים אחרים משתפים» 3 (C), «## מה מספרים על ההדרכה?» 2 (2025 webinars), «## תלמידים ממליצים» (`/keto-next`), «## משתתפים מספרים מה השתנה להם בתהליך» (`/cleansing`), «## משתתפים ממליצים» (`/webinar-cleansing`), «## מה אומרים על קרן» (`/bach-trauma-webinar`), «## חברי המועדון משתפים על החוויה» (`/vip-club-2`), «## אז.... מה מספרים עלינו?» (`/join-club`).
- Named heading testimonials, `/mind-journey` only (5): «## שלי בן שם, נטורופתית ומטפלת במגע , משתפת:» + «## ״קיבלתי כלים להבין מאיפה המטופל מגיב ולהפסיק לקחת את זה אישי. ...״.» + video file; placed after the pain, after the method, after benefits, after the lecturer and after the syllabus.
- How many and where: A = 2 blocks on 12/16 (one just before the lecturer, one just before the price); `/symptoms-language` 4; B = 1 block near the end (15/16); C = 1 block (after syllabus); `/bach-trauma` = 3 (after «למי», after the lecturer, last block of the page).
- Text format when present: "> <quote>" then "> <name> <profession>" (`/bach-trauma`: «> אהבתי במיוחד שאנחנו לומדות את התמציות מתוך עצמנו וטיפול בעצמנו… ...» / «> ורד רוטנברג מטפלת הוליסטית»; `/herbs`: «> ליליה מורה בחסד עליון, אני פשוט מעריצה אותה.» … «> ליה דבוריןנטורופתית, פסיכותרפיה וייעוץ רוחני» — name and title run together in the crawl). Quotes speak about the lecturer and about the gain in confidence or skill.

### 4.2 Lecturer bio
- Heading forms: "## אודות המרצה: <שם>" 15 landing pages (mostly B; also `/master-lab`, `/keto-next-2`, `/keto-next-together`) + 2 webinars; «## אודות המרצים» / «## אודות המרצות» with one H2 per name (3 B pages). Build A prefers benefit-framed headings: «## ליליה גולובטי - המרצה והמומחית לצמחי מרפא» (`/herbs`), «## דבורי גתי יוסף - המנחה שמביאה את התשאול המרפא לקליניקה» (`/healling-questioning`), «## דבורי גתי יוסף המטפלת והמרצה שמובילה את הקורס» (`/bloodtype-applied`), «## אמיר פרלמן מאסטר צ'י קונג רפואי ומומחה בריאות טבעית ופטריות מרפא» (`/fungus`), «## מרצה הקורס שלכם: שרון צור» (`/blood-urine`), «## המרצה שמאחורי הקורס - שרון צור» (`/natural_nutrition_basics`), «## הכירו את המרצה: ענת דבוש» (`/hands-nails`), «## מנחת הקורס שלכם: תהל עלמה בארי» (`/mind-journey`), «## מנחת הסדנה: דבורי גתי יוסף» (`/live-blood-type`), «## המנחה שלכם – מומחה מוביל בבריאות האישה: ד״ר רואי גוניק» (`/womens-health-specialization`). Several lecturers: «## המומחיות שמאחורי הקורס - המרצות שלכם» (`/trauma`), «## המנחות שלכם בתוכנית» (`/symptoms-language`), «## המומחיות שמלוות אתכם בדרך» (`/gastroenterology-specialization`), «## המומחים שילוו אתכם במסע השליחות שלכם» (`/integrative-oncology`), «## המנחים בסדנה» (`/cleansing`).
- Length: B 11–106 words (credential lines); A single lecturer median ≈93 (28–316); multi-lecturer up to ≈387 (`/integrative-oncology`, 5 people).
- Content order in A (e.g. `/bloodtype-applied`, `/blood-urine`): role at the club → years and volume («לאורך **כ-30 שנים** ... **טיפלה באלפי מטופלים והנחתה מאות מטפלים,**») → books/teaching posts/education → a closing sentence about what this gives the reader («בגישה הזו, הקורסים של שרון מספקים **גם ידע תיאורטי עשיר וגם כלים מעשיים** ...»). `/fungus` tells an origin story (trip to China). A lecturer quote can follow as H2 (`/fungus`: '## «ידע אמיתי לא מגיע מספרים או קורסים מסחריים - - הוא נבנה בשטח, ...»').
- Position: A, right after testimonials #1 (13/16); B, after the price (16/16); C, after the syllabus/testimonials; 1027, after the syllabus.

### 4.3 Numbers and authority lines
- "15,000" appears on 40/42 landing pages, 7/8 webinars (not `/webinar-healling-questioning`), `/join-club`, `/vip-club-2`.
- Club tenure: «כבר 13 שנים אנחנו כאן בשבילכם» (`/join-club`), «ומלווה כבר מעל 13 שנים» (`/vip-club-2`); nonprofit status: «בניהול טבע קלאב – מלכ”ר» (`/join-club`), "## קהילת הבריאות מנוהלת ע"י עמותת טבע קלאב" (`/community`).
- Hero statistics: «## לפחות 65% מהמטופלות ברפואה משלימה הן נשים עם קשיים מורכבים» (`/womens-health-specialization`), «ולהעלות את סיכויי ההחלמה ב‑30%» (`/integrative-oncology`), «השיטה מסייעת למעלה מ- 90% מהמיישמים אותה.» (`/live-blood-type`).
- Program numbers inside "includes": «הקורס כולל **8 פרקים מרכזיים,24 שיעורים** דיגיטליים» (`/herbs`), «**12 דיונים קליניים חיים**» (`/gastroenterology-specialization`), «במשך **28 מפגשים**» (`/bach-trauma`).
- Lecturer years: «נטורופטית והרבליסטית קלינית עם ניסיון של מעל מ־35 שנה.» (`/herbs`) vs «**עם ניסיון של 40 שנה.**» (`/gastroenterology-specialization`) for the same lecturer — a fact inconsistency to avoid repeating.

---

## 5. Who-for, syllabus, includes, what-you-get, FAQ

### 5.1 «למי» (who it is for)
- Present on 16/16 A, 3/3 C, 4/16 B, 9/9 webinar-type pages.
- Format: 3–7 bullets "- " each naming a therapist type and its desire. Three patterns:
  - bold profession lead: «- **מטפלים ברפואה משלימה** שרוצים להשתמש בתוספי תזונה **ככלי טיפולי יומיומי** ומדויק בקליניקה.» (`/supplements-applied`); «- **לנטורופתים:** שרוצים לשלב פטריות מרפא ...» (`/fungus`, cloned into `/master-lab`);
  - situation lead: «- נטורופתים והרבליסטים **שלמדו צמחי מרפא** במסגרת הלימודים, אך מרגישים **בלבול וחוסר ביטחון** בבחירת צמחים ובהרכבת פורמולות.» (`/herbs`);
  - closing catch-all in italics: «- _כל מטפל או מטפלת שרוצים כלי טיפולי משמעותי וחזק, ..._» (`/herbs`).
- Optional close after the list: «אם הגעתם עד כאן, כנראה שכבר ברור לכם ... **זה הזמן שלכם להצטרף לקורס.**» (`/supplements-applied`); «**הקורס מתאים למטפלים מוסמכים שמעוניינים להשלים את הידע הקליני שלהם בטיפול בטראומות מלחמה.**» (`/trauma`).
- "Not for" counterpart on 3 pages: «## למי ההשתלמות לא מתאימה?» (`/metabolic-approach-treating-breast-cancer`), «## למי ההדרכה לא מתאימה?» (`/webinar-cleansing`), «קהילת הבריאות של טבע קלאב כנראה פחות תתאים למי ש:» (`/community`).
- Length: A median ≈109 words; C 128–222.

### 5.2 Syllabus
- Headings: «## סילבוס הקורס» (10 pages), «## הנושאים הנלמדים בקורס» (10, all B), «## סילבוס התכנית», «## סילבוס התכנים הדיגיטליים», «## סילבוס הקורס - מה לומדים?», «## מבנה הקורס - כל המפגשים, הכלים והתרגולים», «## כאן מתחיל עומק ההתמחות: סילבוס», «## סילבוס הסדנה», «## סילבוס הקורס:» (`/bach-trauma`, `/symptoms-language`).
- Formats (length: A median ≈281 words, 108–614):
  1. Bold chapter title + «בפרק זה ...» paragraph (`/herbs`, 6 times): «**מושגי יסוד בעולם הצמחים**» / «בפרק זה תלמדו מה הופך צמח לצמח מרפא, אילו **חומרים פעילים מרוכזים** בו וכיצד הם משפיעים על הגוף. ...»
  2. Bold chapter title + one dense content line (`/blood-urine`, `/master-lab`): «**ברזל ובדיקות הקשורות**» / «פריטין, טרנספרין, TIBC, RDW ,12B ,פולאט ...»; `/master-lab` adds «**פרוטוקולים לטיפול.**» after each system.
  3. Lesson label + bold title + bullets (B, 10 pages): «שיעור 1» / «**מבוא**» / «- סוגי חסמים בטיפולים.» (`/focusing`).
  4. Plain stage title + «בשלב זה נלמד ...» paragraph, after a one-paragraph intro (`/healling-questioning`: «הקשבה איכותית» / «בשלב זה נלמד להקשיב באופן המאפשר לקלוט מידע מעבר למה שנאמר במילים בלבד, ...»).
  5. Topic blocks of bullets closed by a bold practicum line (C): «**כבד וכיס מרה**» … «- **ימי השתלמות: כבד וכיס מרה.**» (`/gastroenterology-specialization`), with an intro «הסילבוס בנוי כך שהוא מכסה בצורה שיטתית את רצף **הפתולוגיות, הבדיקות, הדיאגנוסטיקה והיישום הקליני של מערכת העיכול**. ...»
  6. Two H2 parts with session counts (`/bach-trauma`): «## חלק ראשון: השפה הקלינית (19 מפגשים)» / «## חלק שני: פרחי באך לטיפול בטראומה (9 מפגשים)», bullets opening with a bold sentence («- **תשתיות לפני סימפטומים.**»).

### 5.3 «מה כוללת התוכנית» (includes)
- 16/16 A, 3/3 C; B uses the «## איך מתנהל הקורס?» boilerplate (16/16).
- Format in A: one intro paragraph, then 5–8 bold sub-titles each with a 40–80-word paragraph. The recurring sub-blocks: digital content («**התוכנית הדיגיטלית המקצועית**», «**הקורס הדיגיטלי המקצועי**»), flexibility («**למידה בגמישות מלאה 24/7**», 7 pages), support («**תמיכה מקצועית יומיומית**» 5 pages, «**תמיכה יומיומית בקבוצת ווטסאפ מקצועית**» 5 pages), materials («**חומרים נלווים שיעשו לכם סדר**», «**מצגות וחומרים נלווים שיעשו לכם סדר**»), certificate («**סיום הקורס ותעודת הסמכה**», «**תעודת סיום קורס מקצועית**», 8 pages), and live elements where they exist («**תרגול זוגות לייב בזום עם פיקוח מקצועי (סופרויז’ן)**» `/healling-questioning`; «**מפגש פרונטלי אצל אמיר פרלמן – חוויה מעשית ואינטנסיבית**» `/fungus`).
- C builds it as stages: «**שלב 1 – ...**» … «**שלב 5 – ...**» (`/womens-health-specialization`) and adds career items («**שיווק ומיתוג אישי כמומחים באונקולוגיה אינטגרטיבית**», «**הפניות מטופלים חולי סרטן**» on `/integrative-oncology`).

### 5.4 «מה תקבלו» (what you get)
- In B it is the benefits list right after CTA 1: «## מה תקבלו בקורס ייחודי זה?» (10 pages). In A it is usually phrased as an outcome list («יאפשר לכם», section 1.1 row 8); «## מה תקבלו בתהליך הזה:» (`/cleansing`) and «## מה תקבלו בסדנה?» (`/live-blood-type`) on workshops. `/bach-trauma` uses «## מה מקבלים:» for the certificate + gift just before the price.

### 5.5 FAQ
- 7 pages: `/bach-trauma` «## שאלות נפוצות:» (10 questions, 350 words, after the price), `/gastroenterology-specialization` and `/integrative-oncology` «## שאלות ותשובות:» (8, 388 words, after «למי», before price #2), `/bloodtype-applied` «## שאלות ותשובות» (9, 324 words, between who and syllabus), `/cleansing` «## שאלות ותשובות» (6, 202 words, after the price CTA), `/metabolic-approach-treating-breast-cancer` «## מה ההתלבטות שלך?» (8, 302 words, before the price), `/webinar-healling-questioning` «## שאלות נפוצות» (6, 179 words, last block).
- Format: question as a plain line in the reader's first person, ending "?", then a short answer paragraph that often starts «כן.» / «לא.» / «אין בעיה –». Examples: «אם אני מצטרפ/ת עכשיו להתמחות, אילו נושאים אלמד בהמשך?»; «האם צריך ניסיון קודם בטיפול בעיכול?» → «לא. ההתמחות בנויה כך ...»; «למה זה במחיר כזה נמוך?» → «כי זה ידע שמטפלים רציניים צריכים להכיר.»; «ומה אם אחמיץ מפגש?»; «ההסמכה מוכרת?».
- Topics covered: prior experience, weekly time, live support, certificate and exam, missed sessions/recordings, admission/fit, price, fit for non-therapists, how the course differentiates the therapist.

---

## 6. Webinar registration page template (8 webinar pages + `/not-only-belly`)

Two builds:

**2025 webinar** (`/keto-webinar`, `/lab-check-webinar`; ≈450 words) is build B without a price:
1. No title heading; opens with pain lines: «מטפלים מובילים לא יכולים / להרשות לעצמם להישאר מאחור!» … «**רוצים להפסיק להרגיש מאחור ולהיות בביטחון מלא להביא מטופלים לתוצאות?**»
2. Club line «... מזמין אתכם להדרכה ייחודית מסוגה / **עם המומחה יגאל קוטין:**» + webinar title.
3. «## יום שלישי | 22.07.25 | בשעה 20:00 | בזום»
4. «## לחצו כאן והכירו את התזונה הקטוגנית הטיפולית» + «[כפתור: אני רוצה להרשם להדרכה על תזונה קטוגנית]»
5. «## בהדרכה ייחודית זו תגלו:» (bullets)
6. TEVA CLUB block «## מזמין אותך להדרכה מרתקת עם יגאל קוטין, המיועדת ...»
7. «## זו לא עוד דיאטה – זו גישה טיפולית מהפכנית! לחצו כאן כדי להרשם» + «[כפתור: הבנתי את העניין ואני ממש רוצה להרשם להדרכה]»
8. «## למי ההדרכה מתאימה?» (22–35 words)
9. «## לחצו כאן והפכו את הקליניקה שלכם לבלתי ניתנת להחלפה!» + «הגיע הזמן לשדרג את הטיפול שלי עם תזונה קטוגנית»
10. «## אודות המרצה: יגאל קוטין»
11. «## מה מספרים על ההדרכה?»
12. Title as H2, «## לחצו כאן והתקדמו לדור הבא של הטיפול» + «[כפתור: קדימה, קחו אותי להרשמה להדרכה]», then "לאחר הרשמתך, יישלח אליך למייל קישור להדרכה / **״<כותרת>״.**"

**2026 webinar** (`/symptoms-language-webinar`, `/webinar-ecotherapy`, `/webinar-anti-aging-biohacking`, `/webinar-cleansing`, `/webinar-healling-questioning`, `/not-only-belly`; 319–1,057 words, median ≈515):

| # | Block | Pages (of 6) | Real text |
|---|---|---|---|
| 1 | Eyebrow H2 | 6 | «## הזמנה לוובינר» |
| 2 | Title H2 (hook or question) | 6 | «## הגוף מדבר בשפת התסמינים ולמה רוב המטפלים שומעים רק חצי משפט»; «## איך לבנות מוטיבציה ומחויבות אצל מטופלים כבר בפגישה הראשונה»; «## מרגישים שהגוף כבר לא מגיב כמו פעם?» |
| 3 | Subtitle H2 (format + promise) | 6 | «## וובינר עומק למטפלים שחושף איך תסמין גופני נוצר מתודעה ואיך מזהים את השורש במקום לטפל שוב ושוב בסימפטום»; «## וובינר מקצועי למטפלות ולמטפלים בהנחיית דבורי גתי יוסף | מועדון המטפלים» |
| 4 | Date line H2 | 6 | «## יום שלישי | 30.06.26 | בשעה 20:00 | בזום» (always 20:00; repeated lower down on `/webinar-healling-questioning` and `/not-only-belly`) |
| 5 | Terms line | 3 in the hero (+ `/webinar-ecotherapy` near the end as «## חשוב לדעת»: «- ההשתתפות ללא עלות / - מספר המקומות מוגבל / - ההשתתפות מותנית ברישום מראש») | «## בזום – מכל מקום שנוח לך | ללא עלות מספר המקומות מוגבל | מיועד למטפלים בלבד»; «## השתתפות ללא עלות | מספר המקומות מוגבל | הקלטה לנרשמים»; «## ההדרכה ללא עלות, אך מספר המקומות מוגבל מהרו להרשם עכשיו ולשריין מקום:» |
| 6 | CTA 1 (at 33–98 words) | 5 (`/webinar-ecotherapy` has no CTA in the crawl, only the form at the end) | «## לחצו כאן והצטרפו להדרכה» + «[כפתור: כן, אני רוצה להרשם לוובינר]» (5) / «[כפתור: כן, אני רוצה לשמור מקום בוובינר]»; `/symptoms-language-webinar` «## לחצו כאן והתחילו להבין את הגוף!» |
| 7 | Pain narrative (80–140 words) | 6 | «**כולנו מכירים את הרגע הזה בקליניקה**» / «המטופל מגיע.» …; «**כולנו יודעים שיש קשר בין גוף לנפש**» |
| 8 | Club line (placement varies) | 6 | in the body («... מזמין אתכם לוובינר מקצועי ייחודי מסוגו.») or as a block near the end («## מי מזמין אתכם?» / «## מועדון המטפלים הישראלי – טבע קלאב» / «## מועדון המטפלים הישראלי – טבע קלאב הקהילה והאקדמיה שהכשירה וליוותה למעלה מ־15,000 מטפלים ושוחרי בריאות בישראל – בשילוב ידע, עומק, אחריות וראייה טיפולית רחבה.») |
| 9 | What you'll learn | 6 | «## מה נלמד בוובינר?»; «## מה יקרה בוובינר?»; «## בהדרכה הייחודית הזו תגלו:»; «## מה המשתתפים ילמדו:» |
| 10 | What you'll leave with | 2 | «## עם מה תצאו מההדרכה?»; «## עם מה נצא מהוובינר» |
| 11 | Who | 6 | «## למי הוובינר מתאים?» (3); «## למי ההדרכה מתאימה?»; «## למי מיועד המפגש?»; often closes with «אין צורך בידע קודם.» |
| 12 | Mid CTAs | 5 (heading only on 4; real buttons on `/webinar-cleansing`) | «## לחצו כאן והצטרפו להדרכה»; «## מתאים לכם? לחצו כאן והרשמו!»; `/webinar-cleansing`: «[כפתור: לרישום מהיר להדרכה >> לחצו כאן!]» |
| 13 | Host | 6 | «## מי מעבירה את הוובינר? דבורי גתי יוסף»; «## מנחת הוובינר - ליאורה צביקלר ברגר»; «## על המנחה: ליליה גולובטי»; «## מנחה: לירון לסר» (28–144 words) |
| 14 | Details slot | 5 | «## פרטי ההדרכה» (no text captured; probably a date/zoom widget, uncertain) |
| 15 | Close | 6 | «## זה הזמן להירשם» + registration form (2); «## לסיכום: המטופל מספר איפה כואב. הגוף מספר על התודעה שיוצרת את הכאב.»; «## לא יכולים להשתתף בשידור החי? אין בעיה, הקלטת הוובינר תישלח לכל הנרשמים.» + «## הרשמה לוובינר הירשמו עכשיו ושמרו לעצמכם מקום בוובינר.» |

Form fields captured on `/symptoms-language-webinar` and `/webinar-ecotherapy`: "טופס הרשמה לוובינר / <כותרת> / שם פרטי / שם משפחה / כתובת אימייל / טלפון / המשפט שהכי נכון עבורך: / אני מטפל/ת ואני חבר/ה במועדון המטפלים הישראלי / אני מטפל/ת ואינני חבר/ה במועדון המטפלים הישראלי / אינני מטפל/ת / מקצוע טיפולי / ההרשמה ללא עלות | הידע עמוק | היישום מיידי".

**How a webinar page differs from a course page**
- No price block; replaced by "free + limited seats (+ recording)" in the hero (3/6 2026 pages; `/webinar-ecotherapy` near the end) and repeated as scarcity (`/webinar-cleansing` puts it in three CTA headings).
- The date line is a hero element.
- Fewer, closer CTAs (3–5); only the first has a captured button; button prefix «כן, ...» exists only here and on recorded lectures.
- No syllabus, no includes, no lecturer authority ladder; testimonials on 4/9 pages only (`/keto-webinar`, `/lab-check-webinar`, `/webinar-cleansing` (media), `/bach-trauma-webinar`).
- Optional outcome block («עם מה תצאו»), optional "not for" (`/webinar-cleansing`), FAQ only on `/webinar-healling-questioning`.
- The page names its course as the next step: «טעימה משמעותית מהגישה המקצועית שעומדת בבסיס קורס “התשאול המרפא”» and FAQ «האם הוובינר קשור לקורס “התשאול המרפא”?» (`/webinar-healling-questioning`). The course pages close the loop with webinar-participant prices (section 3.4).
- Vocabulary flips between «וובינר» and «הדרכה» on the same page (heading «## לחצו כאן והצטרפו להדרכה» over button «כן, אני רוצה להרשם לוובינר»).

---

## 7. Club / membership page template (`/join-club`, `/vip-club-2`, `/community`, `/discounts`)

These pages have almost no «## לחצו כאן» headings and few H2s; most structure is in short unmarked lines (they were ported from Rav Messer: `ravpage/Club membership` is `/join-club` almost line for line, `ravpage/Colleagues of the Teva Club association` is `/community`).

Shared order (join-club, vip-club-2, community):
1. **Hero without H2**: name + promise + button. `/join-club`: «ברוכים הבאים / למועדון המטפלים הישראלי / כל כך טבעי לנו להיות ביחד» + «[כפתור: להרשמה למועדון >> לחצו כאן]». `/community`: «קהילת הבריאות של טבע קלאב / קהילה לשוחרי בריאות שמבקשים לשמור על / איכות חיים, חיוניות ובריאות טבעית לאורך שנים» + «[כפתור: הצטרפו לקהילת הבריאות של טבע קלאב]». `/vip-club-2`: «מועדון המטפלים הישראלי / המקום שבו מטפלים כבר לא לבד».
2. **"If you…" pain list**: «אם אתם מטפלים ש…» (7 lines, `/vip-club-2`); «אם אתם...» (8 bullets, `/community`) + button «כן, זה בשבילי – אני רוצה להצטרף».
3. **Founder letter in first person, signed**: `/vip-club-2` «כמה מילים ממייסדת המועדון / **דבורי גתי יוסף**» (≈250 words: «גם אני הייתי שם.» … «**אי אפשר לצמוח לבד.**»); `/community` letter ending «— / דבורי גתי יוסף / מנהלת אקדמית, טבע קלאב»; `/join-club` open letter «**מטפלים יקרים,**» with «כבר 13 שנים ...» and «**אלפי מטפלים כבר בחרו להתקדם איתנו – מצטרפים?**».
4. **Benefits by category**: `/join-club` «## אז.... מה מחכה לכם במועדון?» with bold category titles («**ידע זה כוח**», «**קהילה צועדים ביחד**», «**ביטחון – מטפלים בראש שקט**», «**הטבות ענקיות – משתלם בכיס!**», «**קידום ומיתוג הקליניקה שלך – כדי שכולם יכירו אותך**»), each line tagged by tier («לחברי המסלול המשודרג VIP בלבד» / «לחברי המסלול הרגיל + המשודרג VIP»). `/vip-club-2` «חלק מהדברים שמועדון המטפלים יעניק לכם» (10 titled tiles, 1–2 sentences each), then «## איך זה נראה בפועל?» (long), then «### מה תקבלו כחברים במועדון:» with per-perk value («**(שווי 1,788 ₪)**», «**(שווי 250 ₪)**»). `/community` «מה מקבלים כחברי הקהילה?» + button «אני רוצה גישה לכל זה».
5. **Who / who not**: `/community` «## למי הקהילה מתאימה?» + transition «אנחנו מאמינים שקהילה טובה נוצרת כאשר האנשים בה מחפשים דברים דומים. / לכן חשוב לנו גם להבהיר למי הקהילה פחות מתאימה.» + button «זה בדיוק בשבילי – אני מצטרף» + not-for list.
6. **Testimonials slot** (media): «## אז.... מה מספרים עלינו?» / «## חברי המועדון משתפים על החוויה».
7. **Faculty roster**: «## נבחרת המרצים של מועדון המטפלים» with "### <שם> - <תפקיד>" and pipe-separated credentials (`/join-club`, `/vip-club-2`); `/community` «## חלק מהמומחים לבריאות המלווים את הקהילה».
8. **Price as a story or a plain line**: `/vip-club-2` «## מה המחיר?» … «במחיר הצטרפות של **247 ₪ לחודש בלבד** / אבל זה לא המחיר שתשלמו היום!» / «## הטבת הצטרפות לחברים חדשים:» / «במקום ~~247 ₪~~ רק ב-133 ₪ לחודש!» / «(טבע קלאב שומרת לעצמה את הזכות לבטל את ההטבת ההצטרפות בכל עת)». `/join-club` «## ההשקעה בחברות במועדון המטפלים» / «## ארזנו לכם המון ערך מקצועי ואישי בשני מסלולי חברות ובמחיר שווה לכל נפש:» / "## ✓ מסלול רגיל - 50 ש"ח לחודש. ✓ מסלול VIP משודרג- 133 ש"ח לחודש." / "## לחצו כאן ובחרו את המסלול המועדף עליכם" + «[כפתור: אני רוצה להרשם למועדון המטפלים הישראלי]». `/community` price in the button: «[כפתור: הצטרפו לקהילת הבריאות – 55 ₪ לחודש]» + «## הצטרפות לקהילה :» / «55 ש”ח לחודש בלבד».
9. **Payment terms block** (join-club, community): «**מידע לגבי התשלום:**» / «תשלום חודשי בסך ... יורד בהוראת קבע מכרטיס האשראי שלך, מבלי לתפוס מסגרת אשראי.» / «הרישום מחייב לשנה לפחות.» and what arrives by email.
10. **Nonprofit block**: "## קהילת הבריאות מנוהלת ע"י עמותת טבע קלאב / (מלכ”ר ללא מטרות רווח)" (`/community`); "**על עמותת טבע קלאב - מועדון המטפלים הישראלי**" (`/vip-club-2`).
11. **Close** (`/vip-club-2`): pain recap «**אז אם גם אתם…**» … «****תעצרו רגע.****» / «****יש דרך אחרת.****» … «****זה הזמן שלכם להצטרף למועדון המטפלים הישראלי****» + «להצטרפות למועדון המטפלים VIP» (this text-link CTA appears 7 times on the page; no «לחצו כאן» headings).

CTA counts: `/community` 5 buttons; `/join-club` 2; `/vip-club-2` 0 buttons, 7 text links; `/discounts` 0 (links «לחצו כאן» inside lines).

`/discounts` is a benefits catalogue, not a sales page: intro «הטבות לחברי טבע קלאב / גישה למוצרים, חנויות והטבות שנבחרו בקפידה, ...» → per partner: H2 benefit title («## מוצרים לטיפול באיכות רפואית») + «## הטבה לחברי טבע קלאב:» + one-line offer («25% הנחה קבועה על מוצרי החנות») + link line («לחנות EBR בהטבת מועדון לחצו כאן») → «## איך מממשים את הטבת המועדון בביו גאיה?» (steps) → «## הטבות נוספות לחברי טבע קלאב» with one H3 per perk and one line each («### פוליסת הביטוח לקליניקה - הטובה ביותר במחיר אטרקטיבי לחברי מועדון המטפלים» / "פוליסת אחריות מקצועית אישית + צד ג' מוזלת | לחברי מועדון המטפלים 850 ש"ח.").

---

## 8. What the 1027 pages do differently (`/bach-trauma`, `/bach-trauma-webinar`)

`/bach-trauma` (course, 1,880 words) against build A:
1. **Heading levels**: the only course page with an H1 (with `/קורס-פטריות-מרפא`): eyebrow question «## טיפות מרפאות?» → «# קורס הסמכה בפרחי באך לליווי תהליכי עומק רגשיים בדגש טראומה» → antithesis tagline «## טיפות לבד לא מרפאות. מטפל שיודע להחזיק תהליך, כן.» → logistics H3 «### פתיחה: **13.12.26** | 28 מפגשים זום לייב» → credential line «בהנחיית קרן חן – 30 שנות קליניקה, מוסמכת מרכז באך בלונדון». Uses 7 H3s (A pages use 2).
2. **First button at 39 words**, before the club line. The club line comes after the button and is rewritten as a pitch: «...מזמין אתכם לקורס שמלמד את מה שרוב לימודי פרחי באך משאירים בחוץ: / איך בונים ומובילים תהליך.»
3. **No «## לחצו כאן» headings at all**; 5 bare buttons, the first four variants of «אני רוצה להצטרף!» and the fifth personal: «אני רוצה ללמוד עם קרן». Gaps are wider (median 337 words vs 199) and **no button follows the price, FAQ or closing line**.
4. **Section names are short labels**, not benefit sentences: «## הקורס יוביל אתכם:», «## מאיפה אתם מתחילים?», «## למי מתאים הקורס», «## ככה נראה מסע הלמידה:», «## סילבוס הקורס:», «## המנחה שלכם :», «## מה מקבלים:», «## שאלות נפוצות:».
5. **Admission by a fit call** made explicit as its own section («## מאיפה אתם מתחילים?»: «...**ההצטרפות** עוברת **דרך שיחת התאמה** **טלפונית** **קצרה עם דבורי גתי יוסף**, ...» + «לקביעת שיחת התאמה לחצו כאן ←»), where C only stamps «( מותנה בראיון קבלה)».
6. **Method as experience**: «## ללמוד בגוף ראשון דרך הלימוד הייחודית עם קרן חן , הלב של הקורס» (three chairs: «**בכיסא המטפל**», «**בכיסא המטופל**», «**בכסא הצופה**») and a contrast H3 «### שני מטפלים, אותו מטופל» / «הקורס הזה מלמד להיות המטפל השני».
7. **«למי» as paragraphs with bold audience leads**, one per audience, including a direct address to the already-certified («**מטפלים מוסמכים בפרחי באך**. כן, גם אתם.») and an entry option («תתאפשר כניסה ישירה ל-9 מפגשים אחרונים»).
8. **Testimonials in text, three blocks** (after «למי», after the lecturer, and as the last block), each 2–3 quotes with name + profession; A pages usually have two media blocks.
9. **Logistics spelled out**: days, hours, cameras-on, what is not recorded, and an honest cost note: «(התשלום יעשה ישירות למרצה ואינו כלול במחיר הקורס)».
10. **Price with real numbers, struck anchors and an early-bird date**, a third "full price" tier with «לחלוקה לתשלומים צרו קשר», a gift with stated value, and a sentence explaining the membership year (section 3.2). Then an FAQ of 10 questions after the price (A pages have none).
11. **Lecturer heading without the name** («## המנחה שלכם :»; the name is in the hero and method section), bio ends with how graduates describe her.
12. **Ends on a statement, not a CTA**: «### המטופלים שלכם כבר מביאים אליכם את מה שאין לו מילים. השאלה היא רק אם אתם יודעים להחזיק את זה.»
13. Also formatting: spaced colon in headings («## בוגרים ממליצים :», «## המנחה שלכם :»).

`/bach-trauma-webinar` (recorded lecture, 443 words) against the 741 webinars:
- Eyebrow «## הרצאה למטפלים» (not «## הזמנה לוובינר»), H1 title of three words «# **בין שבר לקשר**», subtitle as H3 question «### **מה עושים כשהמטופל כבר דיבר על הכל,** **והגוף עדיין לא מרפה?**».
- Short club line «מבית טבע קלאב – הקהילה והאקדמיה שהכשירה וליוותה למעלה מ-15,000 מטפלים».
- No date, no "free/limited" line; CTA is a text link with an arrow, four times: «רוצה לצפות בהרצאה←» (no buttons, no «לחצו כאן» headings).
- Labels instead of sentences: «## הבעיה», «## למה דווקא ההרצאה הזאת», «## מה תקבלו בשעתיים», «## למי זה מתאים?», «## המנחות:» (with «### אודות קרן חן» / «### אודות דבורי גתי יוסף»), «## מה אומרים על קרן».
- Benefit bullets with a bold lead and a colon («- **טראומה כרישום**, **לא כאירוע:** הגדרה שמשנה את הדרך שבה ניגשים למטופל.») plus a teaser question («ושאלה אחת שקרן תשאל אתכם במהלך המפגש: **האם טיפות באך יכולות לרפא טראומה לבד?**»).
- Reassurance after the audience list: «לא צריך רקע בפרחי באך.»
- Shares testimonials, bio text and the closing line pattern with the course page: «### המטופלים שלכם כבר מביאים אליכם את מה שאין לו מילים. בואו לראות איך מחזיקים את זה.» — so the 1027 pair is built as one funnel with one voice and a matching last line.
