# The voice of the Teva Club academy

Read from 60 marketing pages (42 course landing pages, 8 webinar pages, 4 club pages, 6 Rav Messer pages), 23 of them
read in full, on 15/11/2026. Every quote between guillemets is exact and `scripts/check.py` finds each one in `corpus/`. A slug like
/herbs means https://academy.tevaclub.co.il/herbs. "N pages" = pages that have it at least once, out of 60, without
the graduates' testimonials. The measured numbers are in `references/stats.json` (`types.voice`, and per type).

## Contents

- The registers: pick one before writing
- The rules
- Address and gender
- Vocabulary
- Lecturer bios and testimonials
- Do not copy (found on the site, banned here)
- Hooks other than the clinic scene (pick one, never stack them)

## The registers: pick one before writing

The site is one voice in four temperatures. They share the core (below); they differ in heat.

| register | where | how it sounds | use it for |
|---|---|---|---|
| **classic** | author 741, Jul 2025 - Apr 2026, most course landing pages (herbs, supplements-applied, blood-urine, master-lab, integrative-oncology, gastroenterology, womens-health, fungus) | template-driven, bold-heavy (40-63 bold spans per 1000 words), benefit stacks, hype adjectives (מנצח, מרתק, עוצמתי, מקיף), "לחצו כאן והפכו למומחים...", "!" in headings and buttons | course landing pages, specializations, the default |
| **late** | author 741, 2026 webinars, cleansing, anti-aging, not-only-belly, community | calm and reflective, inclusive "אנחנו", stanza lines, little bold (8-18 per 1000), no "!" in prose, "not for you if" lists, sober about hype | webinar pages, health-public pages, anything near medical decisions |
| **new (1027)** | bach-trauma, bach-trauma-webinar, Sep-Oct 2026 | literary and clinical: paradox headlines, sensory micro-scenes, verbless clause pairs, functional headings ("## הבעיה"), states the method's limits, none of the classic hype words, CTA «רוצה לצפות בהרצאה←» | the Bach line, trauma and emotional topics, when the user points to these pages |
| **Rav Messer (old)** | tevaclub.ravpage.co.il, 2022-2024 | plainer, informational lists, first-person lecturer, more "!" and emoji, the strongest health claims | do not model new copy on it |

**The core every register shares:** plural address to therapists about *their* clinic and *their* patient; the
club credential line; a gap ("what the training did not give you") closed with practical tools and confidence;
"לא X, אלא Y" contrasts; short sentences, one per line; bold on key fragments; the lecturer's authority through
years and institutions; buttons in the reader's first person ("אני רוצה...").

Measured (all voice pages): sentence median 8 words (landing 9, webinar 7.5), line median 7; plural address 20.7 per
1000 words (landing 26.1), singular 2.5, slash forms 0; bold 38 per 1000 (landing 48); "!" 1.3 per 1000; "?" 4.4;
ellipsis and emoji 0.

## The rules

1. **Talk to therapists in the plural, about their clinic.** Plural imperatives and second-person future; "המטופל"
   and "בקליניקה" in nearly every paragraph (קליניקה 54 pages, מטופל 51). «## לחצו כאן והפכו למומחים בצמחי מרפא»
   (/herbs), «- **תדעו להוביל חולי סרטן בביטחון מלא:**» (/integrative-oncology).
2. **Open a course page with the name, then a promise written as a chain of infinitives or plural imperatives that
   ends in a clinical outcome, with no full stop** (about 30 of 42 landing pages). «למדו להרכיב פורמולות מנצחות מבלי
   לזכור מאות צמחים» (/herbs); «לקרוא בין השורות מה שרופאים לא רואים לקבל מפת דרכים ברורה על מצב המטופל ולהתחיל טיפול
   עם כיוון טיפולי ברור, מדויק ובטוח יותר» (/blood-urine). Then a one-line definition: «הקורס שמלמד איך להשתמש בבדיקות
   דם ושתן כנקודת פתיחה חזקה מול המטופל» (/blood-urine).
3. **The club credential line follows the promise, almost word for word** ("הקהילה והאקדמיה שהכשירה" on 46 of 60
   pages): only the club name bold, an en dash, the line, then "מזמין אתכם ל..." and usually "ייחודי/ת מסוגו/ה" (26 pages)
   and the lecturer's name in bold after "עם». Canonical: «**מועדון המטפלים הישראלי ״טבע קלאב״** – הקהילה והאקדמיה
   שהכשירה וסייעה ללמעלה מ-15,000 מטפלים ושוחרי בריאות להטמיע ידע וכלים להשגת בריאות בשיטות טבעיות, חושפים אותך:»
   (/supplements-applied). Write the grammatical form, «מזמין אתכם להתמחות ייחודית מסוגה:» (/integrative-oncology),
   not "חושפים אותך". The late and new registers soften it: «מבית טבע קלאב – הקהילה והאקדמיה שהכשירה וליוותה למעלה
   מ-15,000 מטפלים» (/bach-trauma-webinar). **The number 15,000 needs the user's yes each time** (it differs between the
   club's own materials; `context/product-marketing-context.md`); without it, keep the line and drop the number.
4. **Stage the problem as a present-tense moment in the clinic, with a real patient doing something, in 4 to 8 short
   lines** (16 of 23 landing pages read, all 8 webinars). «המטופל מגיע עם תסמינים פיזיים ברורים.» (/hands-nails);
   «כמה פעמים חוויתם **תסכול** כשמטופל לא מיישם את ההמלצות, מבטל פגישות, **מאשים אתכם בכישלון** הטיפול» (/mind-journey);
   «בזמן שאתם מבצעים את התשאול, **המטופל בוחן אתכם.**» (/healling-questioning). In the late and new registers the
   scene is a run of tiny observed moments: «המטופל מתחיל לספר, ופתאום משהו נעצר. הנשימה משתנה, המבט בורח, **המילים
   נגמרות**.» (/bach-trauma); «לפעמים זה **מילואימניק** שחזר הביתה אבל הראש עוד שם.» (/trauma). The famous lines are
   rare, use at most one a page: "המטופל יושב מולכם" (3 pages), "ברגע האמת" (4).
5. **Validate the therapist, then name the missing layer** (about 6 pages). «וזה לא בגלל שהכלים שלכם לא טובים, אלא
   בגלל **שחסרה שכבה אחת** בתהליך» (/symptoms-language); «לא כי הטיפול לא טוב ולא כי אתם לא מקצועיים.»
   (/symptoms-language-webinar). The outside reason is usually what the training left out: «במכללות לא מלמדים מספיק
   לעומק על הקשר הזה בין גוף לנפש» (/symptoms-language). Blame the training, not doctors (rule 14).
6. **Close the problem with "not if, but when", or one sharp question.** «והשאלה האמיתית היא לא אם זה יגיע לקליניקה
   שלכם.» (/trauma); «**השאלה** היא **לא אם זה יגיע** אליכם, אלא **מה תעשו כשזה יקרה.**» (/bach-trauma-webinar);
   «מתוך עשרות ומאות צמחים שלמדתם, מה באמת נכון לבחור עכשיו?» (/herbs).
7. **Build on contrasts: "לא X, אלא Y" (25 pages), "לא רק X אלא Y" (18), "במקום" (23).** «המטופל לא מגיע עם בעיה
   אחת, אלא עם סיפור שמשלב כמה תסמינים ומערכות,» and «אבל במקום ביטחון, עולה שאלה. במקום בהירות, עולה בלבול.»
   (/herbs); «בקורס הזה לא לומדים פרחי באך מהספר. לומדים אותם מבפנים.» (/bach-trauma). The reframe "זו לא (עוד) X"
   (about 6 pages): «**זו לא עוד הרצאה על תוספים.**» (/webinar-anti-aging-biohacking).
8. **One idea per line; punchlines as fragments or triads.** Line median 7 words. Classic breaks lines mid-sentence
   with a comma at the end; late and new write stanzas. Triads: verbless with full stops «## שיטה אחת. פחות צמחים. יותר
   תוצאות!» (/herbs); "בלי X, בלי Y, ובלי Z" (12 pages) «בלי לחץ, בלי לוחות זמנים, ובלי לפספס שום פרט.» (/herbs);
   pipes «ההרשמה ללא עלות | הידע עמוק | היישום מיידי» (/symptoms-language-webinar); anaphora «יש הבנה, אבל אין
   מחויבות. יש רצון, אבל אין תנועה.» (/webinar-healling-questioning). Single short lines: «המטופל מגיע.»
   (/symptoms-language-webinar), «גם אני הייתי שם.» (/vip-club-2).
9. **Lists open with a lead-in that ends in a colon and promises what the list gives.** «## כשתשלטו בעקרונות החשובים של
   תוספי תזונה זה יאפשר לכם:» (/supplements-applied); «## כאן הקורס נותן לכם את מה שרוב המטפלים והרופאים פשוט לא
   יודעים לעשות:» (/blood-urine).
10. **Benefits are verb-first bullets, 1-2 lines each, with one or two bold fragments of 2-5 words** (half the
    bullets carry bold; bold spans median 3 words). «להפסיק **להתבלבל בין מאות צמחים,** לעבוד עם **30 צמחי ליבה**
    שנבחרו בקפידה» (/herbs); «לקבל **כלי קליני פרקטי ואמין,** שמאפשר לכם להתחיל כל טיפול ממקום מקצועי» (/blood-urine).
11. **Bold:** the club name in the opener (42 pages), the lecturer's name after "עם", benefit fragments, feature
    labels as whole bold lines «**למידה בגמישות מלאה 24/7**» (/herbs), bullet labels ending in a colon, pain words in
    the problem block, and whole punchline lines «**זה הזמן שלכם להצטרף לקורס.**» (/supplements-applied). Classic about
    40-60 per 1000 words; late about 10; new few but on the turning word.
12. **End a section with a two-part aphorism joined by an en dash** (about 8 pages). «מטפלים ששולטים במערכת הזו –
    שולטים בתוצאות של המטופלים שלהם.» (/gastroenterology-specialization); «ההבדל בין חולה סובל לבין חולה עם תקווה – זה
    מטפל אחד שעשה את הצעד הנכון.» (/integrative-oncology).
13. **The conditional recap "אם אתם... / אם גם אתם..." leads into "this was built for you"** (21 pages). «אם אתם
    מרגישים שחסר לכם “החלק השני” של הטיפול,» ... «**הקורס הזה נבנה בדיוק בשבילכם.**» (/natural_nutrition_basics);
    «אם הגעתם עד כאן, כנראה שכבר ברור לכם שתחום תוספי התזונה הוא **פופולרי ונפוץ,**» (/supplements-applied).
14. **Outcomes are the therapist's skills and confidence: to identify, build, match, feel sure, save time.** Never a
    cure, a recovery percentage, "proven", replacing medication, or an attack on doctors (list below). State the
    limits the way the best pages do: «קורס זה אינו מכשיר לטפל בטראומות חמורות ואקוטיות.» (/trauma); «הליווי בפרחי באך
    משלים את הטיפול של גורמי בריאות הנפש ולא בא במקומו.» (/bach-trauma); «- מצפה לקבל ייעוץ רפואי אישי במקום טיפול אצל
    איש מקצוע.» (/community, in a not-for list).
15. **Exclamation marks: about one per page, in a heading or a button, never in clinical or emotional prose.** No
    emoji in the club's own text (the median is 0; emoji live in testimonials). Late and new pages have none in prose.
16. **Standard spelling, not the site's slips:** להירשם, הירשמו, וואטסאפ, ביטחון, מדויק, תוכנית, נטורופתית; no space
    before "!"; no placeholders.

## Address and gender

- Masculine plural "אתם" is the default. Feminine plural "אתן" and feminine singular address never appear.
- Singular "you" leaks into fixed slots on classic pages ("חושפים אותך:" 12 pages, "מזמין אותך ל..." in an old block,
  "שלך" in promise headings). Do not copy it in body text. The new register avoids it with the present tense:
  «רוצה לצפות בהרצאה←» (/bach-trauma-webinar).
- Slash forms (מטפל/ת) only in FAQ questions in the reader's voice «אם אני מצטרפ/ת עכשיו להתמחות, אילו נושאים אלמד
  בהמשך?» (/gastroenterology-specialization), in forms, and in a few buttons. Not in prose.
- Inclusive pairs when inclusiveness is wanted (7 pages): «_כל מטפל או מטפלת שרוצים כלי טיפולי משמעותי וחזק» (/herbs),
  «## וובינר מקצועי למטפלות ולמטפלים בהנחיית דבורי גתי יוסף | מועדון המטפלים» (/webinar-healling-questioning).
  Feminine when the case is a woman: «תבינו את המטופלת בהקשר **רחב והוליסטי**» (/womens-health-specialization).
- "אנחנו" is the club («אנחנו מאמינים שקהילה טובה נוצרת כאשר האנשים בה מחפשים דברים דומים.» /community) or, more and
  more, "we therapists" («בקליניקה אנחנו פוגשים עייפות, בעיות עור, חוסר איזון הורמונלי» /not-only-belly).
- The reader's own first person lives in buttons (50 of 60 pages) and, rarely, in a benefit list (2 pages):
  «## כן אני רוצה להצטרף לקורס וללמוד את השיטה כי זה יאפשר לי:» (/herbs).
- The founder speaks in the first person on club pages: «במהלך **30 השנים** שבהן אני עוסקת בטיפול, בהוראה ובליווי
  מטפלים,» (/vip-club-2).

## Vocabulary

Signature words (pages out of 60): מקצועי 56 · קליניקה 54 · כלים 54 · לחצו כאן 54 · שוחרי בריאות 53 · מטופל 51 ·
מדויק 51 · ייחודי 49 (ייחודי/ת מסוגו/ה 26) · מומחה 47 · תמיכה 46 · להטמיע/הטמעה 45 · בשיטות טבעיות 45 · מענה 43 ·
נטורופת/ית 43 · מטפלים ברפואה משלימה 40 · מעשי 37 · דיוק/לדייק 37 · ביותר 35 · לשדרג 34 · באמת 34 · כל מטפל 33 ·
להפוך למומחים 32 · להוביל 32 · לעומק 31 · בדיוק 31 · זום 29 · בטוח/בטיחות 29 · הוליסטי 27 · עוצמתי 27 · פרוטוקול 27 ·
ברור/בהירות 27 · מרתק 26 · ביטחון 26 · מטפל מוביל 25 · מקיף 25 · ליווי 25 · ארגז הכלים 24 · גופנפש 24 · אחריות 23 ·
ממוקד 21 · לחסוך זמן 21 · פרקטי 20 · מנצח 19 · השקעה מקצועית משתלמת 18 · חיוני 18 · בקצב שלכם 17 · שורש הבעיה 16 ·
בזמן אמת 16 · יישומי 16 · תוצאות אמיתיות 14 · פורמולה 14 · לחדד 14 · בלבול 13 · מקרים מורכבים 13 · ניסוי וטעייה 10 ·
כבר מהפגישה הראשונה 9 · יתרון מקצועי 8 · קולגות 8 · שליחות 7 · להישאר מאחור 7 · גב מקצועי 5 · סיעור מוחות 5.

Collocations: תוצאות אמיתיות · מענה מקצועי מיידי · שורש הבעיה · נקודת פתיחה גבוהה · בשטח / מהשטח · לחסוך זמן יקר ·
להטמיע את הידע · בקצב שלכם · יתרון מקצועי משמעותי · להפוך למטפלים מובילים · כלים מעשיים ליישום מיידי בקליניקה.

House sentences that recur word for word and may be reused in format and feature blocks: «חוויה לימודית מקיפה
ועוצמתית» (18 pages), "שתלווה אתכם לאורך כל הדרך להצלחה" (18), "להרחיב את ארגז הכלים הטיפולי שלהם" (15), "תמיכה
יומיומית בקבוצת" (10), "בלי לחץ, בלי לוחות זמנים..." (9), "תוך חיסכון בזמן והגברת הביטחון המקצועי" (6).

**Never on the site** (0 pages): 100% · ללא מאמץ · אולטימטיבי · טריק · פעם בחיים · אל תחכו · מבצע בלעדי · רק היום ·
ספירה לאחור · נשארו רק (scarcity is "מספר המקומות מוגבל", 7 pages) · הכנסה פסיבית · חופש כלכלי · מיינדסט · קואצ'ינג ·
סקייל · פרימיום · בוטיק · ריטריט · אימפקט · וואו · יאללה · אחלה · סבבה · היי · חברים יקרים (they write "מטפלים
יקרים") · נס · תרופת פלא · קליינט · פציינט (they write מטופל) · אתן. Slang is almost absent (תכלס on one page): add none.
`lexicon.json` → `phrase_check` holds the generic phrases tested in code; `check_voice.py` fails the ones with 0 pages.

## Lecturer bios and testimonials

- **Bio:** third person, present tense: degree or license, years of experience (often bold), institutions and books,
  role in the club, then one sentence on what students get. Heading «## ליליה גולובטי - המרצה והמומחית לצמחי מרפא»
  (/herbs) or "## אודות המרצה: X" (17 pages); a CTA follows (rule in `page-types.md`). Bios are reused word for word
  across pages: reuse the current bio from the facts, do not rewrite it. «בגישה הזו, הקורסים של שרון מספקים **גם ידע
  תיאורטי עשיר וגם כלים מעשיים** שניתן ליישם מיד בקליניקה» (/supplements-applied). Richer bios add an origin story or a
  character line: «כשזה פוגש את עולם האונקולוגיה, יגאל הופך לדמות יציבה שמעניקה למטפלים ביטחון.» (/integrative-oncology).
  The new register lets graduates carry the praise: «הבוגרים שלה מתארים מורה שמלמדת בגובה העיניים, מנגישה חומר מורכב
  בפשטות ובדיוק, ונשארת זמינה לתלמידיה גם אחרי סיום הקורס, כולל מפגשי בוגרים.» (/bach-trauma).
  Webinars use a future line: «בוובינר ליליה תשתף בזווית מקצועית רחבה על המקום המרכזי של מערכת העיכול בחשיבה
  הנטורופתית» (/not-only-belly).
- **Testimonials:** a plain heading, "## בוגרים ממליצים" (46 times), "## מטפלים אחרים משתפים", "## מה מספרים על
  ההדרכה?"; the graduates' words are left as they are, emoji included. Never write one; never put the club's own sales
  line inside a quote block (two 2025 pages did).

## Do not copy (found on the site, banned here)

Cure, recovery and survival claims; "proven"; replacing medication; attacks on doctors; a vaccine-safety insinuation.
`check_voice.py` fails the claim phrases. Found on: /integrative-oncology («להעלות את סיכויי ההחלמה ב‑30%», «בשיטה
האינטגרטיבית המוכחת מארה״ב», "להציל חיים" four times); /aromatherapy-practical («שמנים טהורים הם עוצמתיים בפעולתם, עד
כדי כך שיכולים להחליף תרופות במקרים רבים.»); /symptoms-language («רק מי שמשלב גוף, נפש ותודעה יכול להגיע **לריפוי
מלא**»); /healling-questioning («מחשבה יוצרת מציאות.»); /cleansing («האטה של תהליכי הזדקנות ו״הצערת״ הגיל הביולוגי»);
/keto-next-together («שתחזיר את הגוף שלך עשור אחורה», «עם תוצאות תוך ימים»); /fungus («מחלות דימיאלינטיביות כמו טרשת
נפוצה ופרקינסון», «שהרבה **חברות אחרות לא ירצו שתדעו**»); /vaccines («איזה חיסונים הוכחו כבטיחותיים ואיזה חיסונים
בעלי פוטנציאל לנזק?»); /master-lab («**להימנע מהטעות שרופאים עושים**»). "מוכח/מוכחת" is on 13 pages.

Also not to copy: the slips. Template placeholders live on some pages («## ארומתרפיה יישומית למטפלים: להשלים משפט
ערך» /aromatherapy-practical; «- דבורי: זה נראה לי פחות מתאים. תערכי בבקשה.» /lab-check-webinar), blocks pasted from
another course (the mind-journey problem text opens keto-next-2; the oncology FAQ is the gastro one), facts that differ
between pages (Liliya: «עם ניסיון של מעל מ־35 שנה» on /herbs, «**עם ניסיון של 40 שנה.**» on
/gastroenterology-specialization), "להרשם" (14 pages), five spellings of WhatsApp, and «[כפתור: אני רוצה להצטרף עכשיו
!]» with a space before "!" (15 pages). Facts come from the facts sheet, never from an older page.

## Hooks other than the clinic scene (pick one, never stack them)

- **Pain question** (about 7 pages): «## המטופלים שואלים על דיאטה קטוגנית, קוראים עליה, מתנסים בה ואתם לא בטוחים איך
  להגיב?» (/keto-next-2); «## מרגישים שהגוף כבר לא מגיב כמו פעם?» (/webinar-cleansing).
- **Question and paradox** (new register): «## טיפות מרפאות?» then «## טיפות לבד לא מרפאות. מטפל שיודע להחזיק תהליך,
  כן.» (/bach-trauma).
- **A statistic** (2 pages): «## לפחות 65% מהמטופלות ברפואה משלימה הן נשים עם קשיים מורכבים»
  (/womens-health-specialization). Only with a source in the facts.
- **A belief line** (4 pages): «## המערכת שהכל מתחיל ממנה:» (/gastroenterology-specialization).
- **Webinar label, title, date line** (5 of 8 webinars): «## הזמנה לוובינר», the title, then «## יום חמישי | 30.04.26 |
  בשעה 20:00 | בזום» (/webinar-anti-aging-biohacking). The new register: «## הרצאה למטפלים».
