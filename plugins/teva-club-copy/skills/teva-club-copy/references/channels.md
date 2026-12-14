# Channels: e-mail, WhatsApp and Meta ads

Read on 16/11/2026 from the club's own texts outside the site: 190 Brevo e-mails (`corpus/email/`; 7 from Jul-Sep 2025,
183 from Feb-Nov 2026), 19 automated e-mails (`corpus/email_auto/`), 21 WhatsApp template campaigns (May-Nov 2026) and 73
distinct Meta ad texts (May 2024-Nov 2026). This file holds only what differs from the site: the voice is in `voice.md`,
buttons and short lines in `short-formats.md`. Every quote between guillemets is exact and `scripts/check.py --quotes`
finds it in `corpus/`; " / " marks a line break, "..." a cut. Counts were made with code over the corpus; "N of 190" =
e-mails that have it at least once. The e-mail kinds were assigned by reading each e-mail's subject, preview and opening.

## Contents

- At a glance: what changes outside the site
- 1. The e-mail kinds (190)
- 2. Subject lines and previews
- 3. Openings
- 4. Body
- 5. Buttons and links
- 6. Closings, signatures and the footer
- 7. Automated e-mails (19)
- 8. WhatsApp (21 template campaigns)
- 9. Meta ads (73)
- 10. The numbers: channels against the site
- 11. Do not copy
- 12. Templates
- <event + when, under 8 words>

## At a glance: what changes outside the site

- **Every e-mail is one step of a campaign.** The first symptoms-language webinar (26.02.26) got 13 e-mails in 9 days;
  the motivation webinar (30.06.26) got 12 before it and 3 after. Write the step, not a stand-alone letter.
- **Two audiences in parallel.** 23 subjects were sent twice or more (49 e-mails): one version for the registered, one
  for the rest. On 25.02.26 the registered got «מחר נפגשים בזום| וובינר 26.02.26» (preview «איך להפיק מההדרכה יותר»),
  the others «זה קורה מחר | וובינר שפת התסמינים למטפלים» (preview «הזדמנות אחרונה להירשם»). WhatsApp campaigns are
  named by segment: «וובינר 30.6 פתחו ולא נרשמו», «בוגרי תשאול מרפא -חברי מועדון», «תשאול מרפאה לא חברים».
- **Denser and louder than the site:** emoji 63 per 1000 words (site 0), bold 89.5 (site 38), lines of 5 words (site 7).
- **The current layout is calmer.** The 26 e-mails in the layout that started on 09/09/2026 (arrow "←" buttons, own
  footer) have emoji 12.7 per 1000, bold 42.4, no "!" (the 163 before it: 68.1, 94.2, 2.6). Model new e-mails on it.
- **Named people speak.** The writer says "I" in at least 24 e-mails (19 of them Dvori's: «אני באמת מאמינה שזה אחד
  הכלים המשמעותיים ביותר שמטפל יכול להוסיף לקליניקה שלו.»), guest lecturers co-sign, Noni signs the business and
  hard-sell e-mails. The site speaks as the club.
- **The template adds the service block and footer.** Do not write them into the body (section 6).

## 1. The e-mail kinds (190)

- **Invitation and warm-up, 2+ days before** (54): a free webinar, lecture, seminar or open meeting, 3-9 e-mails per
  event, each from a new angle (clinic scene, origin story, FAQ, a case, "why live"). «שני מטפלים. אותו תסמין. תוצאה
  אחרת לגמרי.»
- **Reminders** (53): day before or two 17 («מחר אנחנו נפגשים, הנה מה שתקבלו»), same day 24 («זה קורה היום ב-20:00 (הערה
  חשובה בפנים)»), last hour or minutes 12 («מתחילים בעוד שעה – לא תהיה הקלטה», «תזכורת: נפגשים בעוד 15 דקות»).
- **Clinical discussion and members' practice meeting** (20): for specialization students, VIP members or a course's
  graduates; announce and remind, with the case of the day. «דיון קליני שלא כדאי לפספס מחר».
- **Recording access** (16): «הקלטת "לשוב אל השלם" מחכה לך». **Sales after an event** (16): course or specialization
  offer, early-bird deadline, objection e-mails: «זה קורה בחצות: ההזדמנות להצטרף במחיר המיוחד נסגרת».
- **Newsletter, monthly** (8): «ניוזלטר פברואר | שפת התסמינים ופעילויות עומק למטפלים».
- **Schedule change** (5), **wartime and holiday content** (5: free tools, a sample letter to patients, a Shavuot
  reflection), **member benefits** (4: partner coupons, a conference discount), **welcome after purchase** (3), **missed
  it, re-run invitation to no-shows** (2: «פספסת את ההדרכה 26.2.26»), **abandoned checkout** (2: «ראינו שהתעניינת בקורס
  "שפת התסמינים"... אפשר לעזור במשהו?»), **other** (2: privacy policy, a one-question survey).

### Skeletons, top to bottom

**Invitation**: title line (the event name, or the hook question «למה תסמינים חוזרים גם אחרי טיפול טוב?») → greeting →
hook in 4-10 one-line paragraphs, a clinic moment with a symptom run as ❗ lines («❗אותו כאב גב.») and the validation
turn of `voice.md` rule 5 («לא כי הטיפול לא טוב. / לא כי אתם לא מקצועיים.») → the event as the answer, "בוובינר תקבלו /
נלמד / תגלו:" and 3-5 emoji bullets → the not-theoretical line (10 e-mails: «זה לא וובינר תאורטי. זה מפגש מעשי שעוסק
במיומנות תשתית בעבודה הטיפולית.») → date block with the free and recording lines → one first-person button → lecturer
in 2-3 lines → sign-off and signer → topic WhatsApp group.

**Day before, registered**: «הגוף מדבר בשפת התסמינים מחר זה קורה» → greeting → «מחר זה קורה 🙂» → the title in quotes →
date line with the link → «💻מומלץ להתחבר כמה דקות לפני תחילת ההדרכה.» → one tip («מומלץ להגיע עם מקרה מהקליניקה שנמצא
לכם בראש») → sign-off. **Not yet registered**: recap bullets «בהדרכה תראו:», «🔔אל תפספסו», date block, «מספר המקומות
בזום מוגבל», the registration button.

**Same day**: «היום ב-20:00 נפגשים להדרכה:» → title → «רגע לפני שניפגש, כמה דברים חשובים:» → ✅ notes: on time
(«✅ההדרכה מתחילה בדיוק בזמן»), the recording policy, why live («✅ההדגמה שנראה היא מסוג הדברים שרואים בדרך כלל רק
בקורסים בתשלום») → «💡 מומלץ להכין דף ועט» → date and link → sign-off. June 2026 adds the length («כ-70 דקות, כולל זמן
לשאלות בסוף.»). **Last hour** (48-218 words): «בעוד שעה מתחילים.» → title → one value line → «🕗 20:00 |🎥 לינק לזום
כאן» → connect early → signer; 15 minutes before: «🌟 בעוד 15 דקות זה מתחיל!», «🔔 אם עדיין לא התחברתם, זה הזמן.»

**Clinical discussion**: «דיון קליני VIP עם איה הוד» → date line → «שלום חברים,» → «הזדמנות להעמיק, ללמוד ולקבל כלים
פרקטיים לעבודה בקליניקה» → «המקרה לדיון» → the case in short lines («אישה כבת 50, / עם עודף משקל ולחץ דם גבוה.») →
2-3 open questions → the fixed block «למה כל כך חשוב להשתתף בדיונים הקליניים?» (4 e-mails) → «אין יותר פרקטי מדיון
קליני» → date again → «נשמח לראותכם בדיון,» → team.

**Recording**: «אנו שמחים לשלוח לכם גישה להקלטת הוובינר:» → title → for whom («💡אם השתתפתם ורוצים לחזור לחומר,» /
«💡אם פספסתם את המפגש,») → until when («ההקלטה תהיה זמינה לצפייה עד 31.07.26») → the main idea in 2-3 lines → button →
the offer hint («בתוך ההקלטה מחכה לכם גם הטבת מחיר לזמן מוגבל») → topic group. A materials e-mail gives each item its
own «לצפיה 👈» button (or numbers them: «01 הקלטת ההשתלמות»), then access per audience («חברי מועדון המטפלים:», «ללא
הגבלת זמן, לכל תקופת החברות.») and a survey «נשמח לשמוע איך היה לכם». **No-show**: «נרשמת להדרכה» → «🚨ב-26.2 לא ראינו
אותך בזום.» → how it went → the new date.

**Sales after an event**, current model (13.11.26): the moment everyone remembers («אם יש רגע אחד שנשאר איתנו מהמפגש,
זה הסיפור של המטופלת עם החרדות מגיל 13.») → «זאת הייתה הצצה.» → course box (name, lecturer, sessions, start date,
hours) → «לקביעת שיחת התאמה לחצו כאן ←» → what you get, for whom (new to the method / already certified) → an aphorism
(«טיפות לבד לא מרפאות. / מטפל שיודע להחזיק תהליך, כן.») → «איך מצטרפים? מתחילים בשיחה.» → «ועוד שני דברים שכדאי
לדעת:» (early price, gift) → syllabus button → reply option → «מחכים לשמוע מכם,» → team. Specializations and the Bach
course take no direct sign-up: «בשלב זה לא נרשמים ישירות.» The older model (Mar-Jul 2026): recap → «זה לא קסם» → «זו
מיומנות קלינית שניתן ללמוד צעד-אחר-צעד» → course bullets → «למה משתתפי הוובינר מצטרפים?» → «💡הטבת משתתפי הוובינר»
with member and new-member prices → ✋ button → «אני באמת מאמינה שזה אחד הכלים המשמעותיים ביותר שמטפל יכול להוסיף
לקליניקה שלו.» → signer → «מעדיפים להירשם טלפונית ?»

**Newsletter**: month line («פברואר כבר כאן והנה כל מה שקורה החודש במועדון המטפלים:») → a clinical thought of 100-150
words («🌿 נקודה קלינית למחשבה», or «הידעת?») → the month in 4 lines («תקציר פעילות החודש», ▪ or 🌟 lines) → «שמרו ביומנים
את הפעילות המקצועית הנהדרת של מועדון המטפלים החודש:» → one block per event: label («אירוע הדגל של החודש | וובינר
למטפלים», «הרצאת החודש | וובינר מקצועי למטפלים»), bold title, "עם <lecturer>", one line, date line, button; clinical
discussions grouped, each with a join-the-specialization button; VIP last → a closing paragraph («ממשיכים ללמוד.
ממשיכים להתפתח.») → «בחרו את הפעילות המתאימה לכם, סמנו ביומנים, והצטרפו.» → «בברכת חודש פורה,» → team.

**Schedule change**: the change in the subject («שימו לב, שינוי במועד | נפגשים בחמישי 22.10 ב-9:00») → «המפגש נדחה
למועד חדש» → new date line → the reason in one plain line → «תודה על ההבנה והגמישות.» → the original content again.
**Benefit**: what was won for members («💥ההטבה שהשגנו לכם: 920 ₪», «אתם זכאים ל־10% הנחה קבועה») → terms → ✋ button.

## 2. Subject lines and previews

- Median 8 words (p10 4, p90 12), 50 characters, longest 99. Previews: 155 of 190, median 7 words, 32 with "|".
- "|" in 32 subjects, a date in 20, a clock time in 21, "?" in 30, "!" in 10, emoji in 4, "[שם פרטי]" in 6, brackets in 9,
  "בפנים" (inside) in 9. Countdown words: מחר 21, הערב 12, בעוד 11, היום 8.
- **Event + date with pipes**: «וובינר עומק למטפלים - הגוף מדבר בשפת התסמינים | 26.2.26», «יום ראשון 25.10 ב-20:00 |
  המפגש שלא כדאי לכם לפספס», «הערב ב-20:00 | אימון עסקי להצלחה עם דבורי & נוני».
- **A clinic question or case**: «כמה מטופלים נשרו לכם החודש», «מה עושים כשהמטופל משתתק באמצע המשפט», «המטופלת הגיעה עם
  מיגרנות. התשובה הייתה במקום אחר לגמרי», «שלושה מטופלים, אף אחד לא התלונן על הבטן, אבל הפתרון הסתתר במערכת העיכול».
- **Two or three short sentences, a reframe** (37 subjects have two sentences): «זה לא לואיז היי. וזה לא רשימת מחלות.»
- **Teaser**: «מה בדיוק תלמדו בוובינר "לא רק בטן"? כל הנושאים בפנים», «אנחנו באוויר! (ההרצאה על אינטראקציות מתחילה עכשיו)».
  **Deadline**: «מחרתיים נסגרים גם ההקלטה וגם הטבת 3,300 ש"ח».
- **The preview carries what the subject left out**: the angle («זה לא חוסר מקצועיות — זו שכבה טיפולית שלא לימדו
  אותנו»), the date («וובינר על טראומה, הקשר הטיפולי ופרחי באך | 11.11 בשעה 20:00»), the catch («לא תהיה כרגע הקלטה»,
  «אחרי 11.10 המחיר חוזר ל-3,950ש"ח») or a small way in («המקרה בדקה 22:55 שווה צפייה»).
- Put the date in the subject only when the date is the news (reminders, changes); otherwise in the preview. A merge tag
  in the subject takes a comma and a space; four of six were glued: «[שם פרטי]יש משהו אחד שלא הספקנו לומר אתמול בוובינר».

## 3. Openings

- A greeting in 141 of 190; 49 open straight with content (all 8 newsletters, 15 of 20 clinical e-mails, 15 of the 26
  in the current layout).
- Forms: "שלום [שם פרטי]" with or without a comma 62 · «מטפלים יקרים,» 37 · «שלום חברים,» 14 · other "חברים" forms 7
  («חברים ומטפלים יקרים,») · «היי [שם פרטי] 🌿» and plain 5 · «[שם פרטי] [שם משפחה] שלום,» 5 (the April 2026 course
  campaign) · «שלום יקרים,» 3 · «שלום למטפלים,» 3 · «מטפלות ומטפלים יקרים,» 2 · bare "[שם פרטי]," 2 · "שלום," 1.
- Personal (merge tag) 74, generic 67. Generic led Feb-Jun 2026 (51 to 45); personal leads since July (28 to 12).
  "[שם פרטי]" appears in 78 bodies; the site never addresses a name. 96 greetings end in a comma; 32 carry 🌿, mostly
  the Feb-Mar 2026 run («מטפלים יקרים,🌿»).
- The greeting is rarely the first line: in 120 of 141 a title line sits above it, the event name or the subject again
  («הגוף מדבר בשפת התסמינים / מטפלים יקרים,🌿»).
- **The line after it** depends on the kind. Reminders and clinical e-mails go to logistics (33): «היום ב-20:00 נפגשים
  להדרכה:», «מחר זה קורה 🙂», «בעוד שעה מתחילים.» Invitations open a hook: a clinic moment «יש רגע כזה בקליניקה שכולנו
  מכירים.», «יש תופעה שחוזרת כמעט בכל קליניקה:»; an origin «שפת התסמינים לא נולדה מספר.»; a question they hear «אחת
  השאלות שאנחנו שומעות הכי הרבה היא:», «רבים שואלים אותנו אם תהיה הקלטה להדרכה.» After an event: thanks («תודה
  שהשתתפתם בהשתלמות») or what we saw («ראינו שנרשמתם לוובינר»).

## 4. Body

**Lines.** Prose lines have a median of 5 words; 76% have 8 or fewer, p90 is 12. One sentence or fragment per line,
each its own paragraph. Lists are emoji-led lines, not "-" bullets. 42% of lines (2,711 of 6,425) are bold end to end:
the turn, the logistics, every list line. The current layout bolds fragments again, like the site.

**Emoji** (181 of 190 e-mails; median 63 per 1000 words, 12.7 in the current layout):
- Pointers: 👈 595 times in 124 e-mails, next to a link and inline as "leads to" («זהו מודל הלמידה האפקטיבי ביותר
  למטפלים: מהשטח 👈אל השטח.»); ⬅ the same in 16 («🌟 בין שבר לקשר ⬅ מה עושים כשהמטופל כבר דיבר על הכול, והגוף עדיין
  לא מרפה?»); 👇 at line end, pointing to the button below («הצטרפות בקישור 👇»).
- Bullets: 💡 (84 e-mails), ✔ (47), ✅ (40), 📌 (36); ❗ for symptom and pain runs (35), ❓ for question runs (27), ⭐ for
  proof, ⭕/❌ for "what it is not". Date block: 📅 (67), 🕗 (40), ⏰ (16), 💻 / 🎥 / 🎦 for Zoom, 💚 or ⭐ before "ללא עלות".
- Tone: 🌿 (59 e-mails) after the greeting or the signer, the club's mark; 🔔 (40) "note this"; 💥 (31) the punch line;
  ✋ (28) the first-person button; 🎁 the bonus.
- They go first in the line (✔ 171 times, 💡 147, 👈 143, ✅ 126); at line end mostly 👈 (291) and 👇 (53). Keep one per
  line, none inside a clinical or emotional sentence.

**Dates and times.** DD.MM.YY in 135 e-mails (D.M.YY 6, four-digit year 4, DD.MM alone 14, in short reminders and
subjects). A pipe line in 82: weekday | date | time | place, the weekday usually bare (57) rather than "יום ..." (27):
«שני | 25.05.26 | 20:00 | בזום», «יום חמישי | 26.02.26 | שעה 20:00», «🕗שלישי | 30.06.26 | 20:00 | 🎦בזום», ranges with
an en dash «ראשון | 06.09.26 | 18:00–21:00». Clock times as 20:00 (143 e-mails; 20.00 in 2); in prose "ב-20:00" (30) or
"בשעה 20:00" (20); "בזום" in 94, Latin "Zoom" in 3. The Feb 2026 run glued the parts («📅 יום חמישי | 26.02.26🕗
20:00🎥 זום💚 ללא עלות»): keep the spaces and pipes.

**Lecturers.** One or two lines, third person, credential and role: «מטפלת ומרצה, 30 שנות ניסיון קליני, מנהלת המרכז
הישראלי לפרחי באך.»; Dvori «מטפלת ומכשירת מטפלים עם למעלה משלושים שנות ניסיון בקליניקה ובהוראה.» and «המנהלת
האקדמית של 'טבע קלאב' ומועדון המטפלים הישראלי.» A whole e-mail can be "why learn from her": «ליליה גולובטי היא
ביולוגית, נטורופתית והרבליסטית עם 40 שנות עבודה קלינית.» Years differ between texts (the site gives Liliya 35 and 40):
take them from the facts. Dvori's own e-mails put her title under her name: «נטורופתית מומחית רפואת גופנפש ותודעה» (21).

**Offer and price.** Webinars say "ללא עלות" (48 e-mails) inside the date block. ₪ (13) and ש"ח (14) both appear; pick
one per text. Prices come as a ladder per audience: «חברי מועדון המטפלים - 30 ש"ח» and «אורחים - 200 ש"ח», or «💰30 ₪
לחברי מועדון המטפלים | 200 ₪ לאורחים»; course benefits by status: «לחברי מועדון המטפלים: הנחה של 500 ₪ ברישום לקורס».
The current price box: «במקום / 3,950 ₪ / עכשיו במחיר מיוחד / 3,300 ₪ / או 10 תשלומים של 330 ₪ / חיסכון של 650 ₪».
A bonus is priced: «בשווי 990 ש"ח (495 ש"ח לחברי מועדון)».

**Urgency, what they actually write.** «מספר המקומות מוגבל | מיועד למטפלים בלבד» (scarcity in 9 e-mails, "למטפלים
בלבד" in 12); the recording as the lever, either way: «לא תהיה כרגע הקלטה לצפייה מאוחרת» or «🎥 הקלטה תהיה זמינה
לנרשמים», then «ההקלטות פתוחות לצפייה לשבוע בלבד»; deadlines «ההטבה בתוקף עד השלמת מכסת התלמידים הראשונה של הקורס.»
(3), «ההטבה בתוקף עד 7 ימים מקבלת המייל», «מחרתיים, 11.10.26 - היום האחרון»; live over recording «אבל הלייב הוא
ההזדמנות היחידה לשאול.»; the group «הקבוצה כבר מתגבשת». "אל תפספסו" 11, "אל תחכו" 5. The current, softest form:
«מאחר שההצטרפות עוברת דרך / שיחת התאמה, / כדאי לתאם אותה כבר היום.»

## 5. Buttons and links

- 189 of 190 e-mails have buttons: 686 in all, median 3 per e-mail; 269 are the e-mail's own action (in 160 e-mails),
  the rest group, service and membership buttons. In the corpus each label appears twice, as a bold line and then as
  `[כפתור: ...]` (the Brevo export): write it once. 16 e-mails have an empty `[כפתור:` line, a broken button.
- Main buttons: 👈 141 of 269 · "לחצו כאן" 88 · ← 45 (all from 09/09/2026) · ✋ 36 · "שמרו לי מקום" 26 · ">>" 5 (63 overall,
  in the old service lines «לשליחת וואטסאפ לשירות לקוחות >> לחצו כאן»). 👇 is never inside a button.
- Grammar: "ל" + action noun in 154 («להרשמה לזום לחצו כאן 👈», «להצטרפות לזום 👈», «לצפיה 👈»); the reader's first
  person in 65 («✋אני רוצה להצטרף לסדנה», «✋שמרו לי מקום בהשתלמות עם אמיר פרלמן»). Current: «שמרו לי מקום בוובינר ←»,
  «כניסה למפגש בזום ←», «לתיאום שיחת התאמה טלפונית ←». Keep it short: seven June 2026 e-mails put the whole title in
  the button («👈 תשמרו לי מקום בוובינר איך לבנות מוטיבציה ומחויבות אצל מטופלים כבר בפגישה הראשונה»).
- **WhatsApp groups**, in 137 of 190: the silent club group «להצטרפות לקבוצה השקטה ״טיפים ומידע למטפלים״ לחצו כאן 👈»
  (98 e-mails name it), and a topic group matched to the event: «הצטרפו לקבוצת ווטסאפ מטפלים במערכת העיכול 👈» (25),
  «הצטרפו לקבוצת ווטסאפ טיפים ומידע לנטורופתים👈» (17), the detox group (15); since Oct 2026 a choice: «הצטרפו לקבוצה
  המתאימה לתחום העיסוק שלכם», «לקבלת תכנים מקצועיים, עדכונים וקישור לוובינר.» The lead-in states the gain: «כדי לקבל
  תזכורת לפני תחילת השידור ותכנים מקצועיים נלווים».
- **Service lines**: «צוות מועדון המטפלים לרשותכם בטלפון/ ווטסאפ 055-883-8818» (64), «לשאלות מוזמנים לפנות אלינו
  בווטסאפ 👈» (42); the older «מוזמנים לפנות לשירות הלקוחות שלנו בימים א-ה, בשעות העבודה» with «בטלפון 055-883-88-18,
  שלוחה 3,» and «או לשלוח הודעה בוואצאפ:»; the current «זמינים עבורכם בכל שאלה» and «דברו איתנו בווטסאפ ←». Offers add
  a phone route «מעדיפים להירשם טלפונית ?» and a reply route (12): «אפשר להשיב למייל הזה או לשלוח הודעה בוואטסאפ,
  ונתאם.» The number appears as 055-883-8818 (53 e-mails) and 055-883-88-18 (65): use the template's 055-883-8818.

## 6. Closings, signatures and the footer

- **Sign-off line, then the signer.** «נתראה בוובינר,» (21), «מחכים לראותך,» (18), «נשמח לראותכם» (31), «בברכת חודש
  פורה,» (newsletters, 11), «מחכים לכם» (17), «באהבה,» (14), "בברכת חברים" (6), «מחכים לשמוע מכם,» (current sales),
  «מתרגשת לפגוש אתכם,» (Dvori). 48 e-mails have no sign-off line.
- **Who signs.** Dvori her own webinars and courses: «דבורי גתי יוסף» with her title line or «מועדון המטפלים הישראלי|
  טבע קלאב». With a co-teacher, the female team voice: «מחכות לפגוש אותך בזום!» and «דבורי גתי יוסף ותהל עלמה בארי 🌿».
  A guest lecturer co-signs with the team: «מחכים לראותך, / ליליה גולובטי וצוות מועדון המטפלים». Noni signs the business
  coaching with Dvori (named together in 18 e-mails) and the personal hard-sell e-mails: «באהבה גדולה ובדאגה
  אמיתית, / נוני שושתרי / מנהל בטבע קלאב». The team signs newsletters, logistics and offers: «צוות טבע קלאב» (54
  e-mails), «צוות מועדון המטפלים הישראלי» (21 as a signature, more inside the service line). "נ.ב." in 9.
- **Membership upsell** before the footer in course offers: «מטפלים, רוצים להנות מהקורס הזה בהנחה מטורפת ומפעילויות
  רבות נוספות?» then «הצטרפו אלינו למועדון המטפלים הישראלי» (drop "מטורפת").
- **Template lines, not body copy.** `corpus/_shared_email.md` holds the lines found in 35%+ of e-mails, removed from each
  file: the service block («בטבע קלאב ובמועדון המטפלים הישראלי, אנו רואים בשירות ערך עליון.», the four extensions
  «שלוחה 1 | חברות והצטרפות» and so on, «מנהלת אקדמית:דבורי גתי יוסף», hours, sender, address) and the membership heading
  «עדיין לא חברים במועדון המטפלים הישראלי?» with «הבית המקצועי והעסקי של המטפלים». Brevo adds them; never write them.
  What stayed in the files below the threshold is the same footer: «ברפואה המשלימה. הצטרפו אלינו» (69 e-mails, the
  second half of the membership line), the silent-group button and a bare phone number at the end.
- **The current layout writes its own short footer**: «עדיין לא חברים? / מועדון המטפלים הישראלי / הבית המקצועי והעסקי
  של מטפלים ברפואה משלימה.» and «הצטרפו אלינו למועדון המטפלים ←», sometimes «מה מחכה לכם במועדון / ✦ / אקדמיה» and so
  on. A new body ends with the sign-off, the signer and at most one topic-group button.

## 7. Automated e-mails (19)

Kinds: webinar registration confirmation or link (6), welcome after payment (4), abandoned checkout or interest (4),
recording on request (2), post-webinar offer (2), benefit code (1). Median 129 words; emoji 27.7 per 1000 (half the
campaigns), no "!" at the median, plural address 36 per 1000, the highest of any type.

- **Confirmation**: title → «שלום [שם פרטי][שם משפחה]» (glued: add a space) → «נרשמת בהצלחה לוובינר עם רון יפה:» → the
  Zoom button at once («להצטרפות לזום לחצו כאן 👈») → «📅 שמרו ביומן:» → date line → one sentence on the gain («בוובינר
  הקרוב תקבלו כלים מעשיים לבניית מוטיבציה, מחויבות והתמדה כבר בתחילת התהליך הטיפולי.») → «מחכים לראותך,» + lecturer
  and team → topic group. The current one (22.10.26): «אישור הרשמה לוובינר מקצועי» → title, subtitle, «בהנחיית קרן חן
  ודבורי גתי יוסף» → «ההרשמה הושלמה בהצלחה!» → three "we will deal with" lines → the date block one item per line
  («שמרו ביומן», «יום רביעי», «11.11.26») → «הקישור לכניסה לזום יישלח אליכם סמוך למועד המפגש במייל ובקבוצות
  הוואטסאפ.» → groups → «מחכות לפגוש אתכם,». The public version adds «אנחנו ממליצים לכם לא להסתפק בזה שנרשמתם,».
- **Welcome after payment**: «איזה כיף שאת/ה איתנו!» (write the plural) → what this step means → every session on its
  own line («19.04.26 | 9:30–13:00») → the fixed Zoom link and password → academy access → «מה הצעד הבא ?» → camera on,
  test Zoom, bring a pen → support. Program materials add a rights notice and «השימוש במידע ובהמלצות הניתנות בשיעורים
  הינן באחריות המלאה של המטפל.»
- **Abandoned checkout**: «ראינו שביקרת בדף של קורס "שפת התסמינים" והתחלת את תהליך ההרשמה.» → the reasons, kindly
  («לפעמים זה פשוט עניין טכני: / עמוד שנסגר / כרטיס שלא עבר») → «למעבר לסליקה מאובטחת והבטחת מקומך» → «מעדיפים לבצע
  תשלום בטלפון?» → «רגע של התלבטות?» → the start date. A paid seminar adds «יש לי שאלה לגבי ההרשמה - חזרו אליי».

## 8. WhatsApp (21 template campaigns)

- Kinds: same-day reminders with the link 9 (one sent 10 minutes before), day-before clinical-discussion reminders 3,
  graduates' practice-meeting notices 3, invitations and sales 6.
- **Length**: median 68 words (27 to 158), 1 to 17 lines; sentence and line median 8 words. Bold 26.7 per 1000, emoji
  35.1 (half the e-mail); 🌿 the most used (13), then 📅 (10).
- **Header**: 12 of 21; it names the event and when: «תזכורת: מחר בבוקר נפגשים לדיון קליני», «הערב ב-20:00 | דיון קליני
  עם עדי וואנו», «תזכורת קצרה וחשובה», «בוגרי ובוגרות התשאול המרפא נפגשים לתרגול».
- **Body**: the date line first or second («📅 חמישי 12.11.26 | ⏰ 20:00», «📅 יום חמישי, 22.10 | 09:00 | בזום»), then 1-4
  lines: the case («מטופל בן 72, עם גזים, ריר ביציאות ותחושת ליחה תקועה בגרון.»), one question, one ask («מוזמנים להגיע
  עם שאלות ולהשתתף / בדיון המקצועי»), signer («מחכים לכם מחר! צוות טבע קלאב 🌿»). Last minute: «אנחנו מתחילים בעוד 10
  דקות בדיוק (20:00) בוובינר בין שבר לקשר» and «קרן חן ודבורי גתי יוסף כבר כאן, המצגת מוכנה, ועשרות מטפלים כבר
  מצטרפים לזום»; live «את החוויה הזו והשיח בחדר אי אפשר לקבל בהקלטה»; door time «החדר ייפתח בשעה 19:50.»
- **Buttons**: exactly one in 20 of 21 (the other adds the opt-out «הפסקת ההודעות השיווקיות»), 2-5 words, no emoji:
  «קישור ישיר לזום», «לכניסה לדיון הקליני», «לוחצים כאן ונרשמים למפגש», «אני רוצה להשתתף במפגש».
- **Different from e-mail**: no "[שם פרטי]" (0 of 21), no footer or service block, one button. Singular "you" slips in
  («כשמגיע אליך מטופל»); Noni's personal invitation is singular and signed («שמרתי לך מקום 🌿», «שלך באהבה ובהערכה»,
  «נוני»). Keep the plural unless the message is a personal note from one named person.
- **Line breaks are approximate**: five texts were glued in the source and re-broken by code (detox graduates, 20.07,
  fatty liver, the Bach invitation, «בדיקה»); the 20.07 reminder is still one line («תזכורת רגע לפני הוובינר שלנו
  הערב:"לא רק בטן"הקשרים הנסתרים»). The campaigns named «בדיקה» and «תזכורת בדיקה» hold the real 11.11 reminders.

## 9. Meta ads (73)

- **Webinar registration ads run long (feedback on 16/11/2026).** On 45-105-word drafts: "הטקסטים ממש קצרים... זה למטפלים,
  לאנשים שקוראים... שיהיה קצת יותר מידע". Aim at 120-200 words, the range of the club's own long ads (the 30.04.26 detox
  ad, the 04.09.26 and 30.08.26 fatty-liver ads): what the reader gets, who it is for, the lecturer, why register.
- **Length**: median 69 words (p10 24, p90 212), shorter every year: 2024 85, 2025 62.5, 2026 45. 10 ads have 30 words or
  fewer (captions to a video: «בסרטון הקצר הזה אני מדברת על מה יוצר מחויבות אמיתית לתהליך»); 12 run past 150 (story
  posts). No bold; emoji median 0 (p90 74 per 1000). Audience: 44 speak to therapists, 29 to the public.
- **Headline** (the `## ` line, 40 of 73, median 7 words): the event and its promise: «התשאול המרפא: כך יוצרים מחויבות
  כבר בפגישה הראשונה», «הפרוטוקול המלא לטיפול טבעי בכבד שומני», «כשהמילים נגמרות: טראומה, הקשר הטיפולי ופרחי באך |
  הירשמו לוובינר ללא עלות». Four 2024 ads wasted it on «לפרטים נוספים או הרשמה לחצו».
- **CTA button** (index.json `cta`): LEARN_MORE 27, SIGN_UP 25, none 15, SUBSCRIBE 2, WHATSAPP_MESSAGE 2, WATCH_MORE 1, BOOK_TRAVEL 1.
- **Hook**: a question in 23 («למה גם מטפלים מצוינים מאבדים מטופלים אחרי הפגישה הראשונה?»); a call-out in 11 («מטפלים
  ברפואה משלימה, תשמעו את זה:»); a shared moment «💬 רגע שכל מטפל מכיר:» then «המטופל מדבר, ופתאום משהו נעצר. הנשימה
  משתנה, המבט בורח, המילים נגמרות.»; the moment in the country «אנחנו מדינה מוכת טראומה, והקליניקות של כולנו מלאות
  באנשים פגועים.»; a reframe «זה לא אתם. / זו השפה של התסמין שלא לימדו אותנו לקרוא.»
- **Body, the 2026 therapist ad** (29.06.26): question → three denials («לא בגלל שהטיפול לא טוב. / לא בגלל המחיר.») →
  the real reason («ברוב המקרים — פשוט לא נוצרה אצל המטופל מחויבות אמיתית לתהליך. כבר בפגישה הראשונה.») → good news →
  event line and title → "נדבר על:" with four ✔️ lines → lecturer in one line → 📅 date | time, 💻 בזום, 🎟️ free | limited
  → «גם אם לא תוכלו להשתתף בשידור החי — הירשמו ותקבלו את ההקלטה. 🎥» → «👈להרשמה לחצו כאן :» (no space before the
  colon). Long posts end on a question: «💬 שאלה אליכם: כמה מטופלים רזים, ללא עודף משקל, הגיעו אליכם עם ממצא של כבד שומני?»
- **Close**: a register word in 29, "לחצו" in 25, 👇 in 17 pointing at the button; the lead form «השאירו פרטים וקבלו
  קישור 👇»; scarcity in 28, now a pipe line «הדרכה למטפלים בלבד | ללא עלות | מקומות מוגבלים» or a condition
  «ההשתתפות ללא עלות, אך מותנית בהרשמה מראש.» Date line «📅 רביעי 11.11 | 20:00–21:00 | זום |» (drop the last pipe).

## 10. The numbers: channels against the site

Medians per text from `stats.json` → `types` (recomputed on the current corpus, same values); "voice" is the site.

| measure | site (voice) | e-mail | automated | WhatsApp | ad |
|---|---|---|---|---|---|
| words per text | 695 | 186 | 129 | 68 | 69 |
| words per sentence / per line | 8 / 7 | 5 / 5 | 5 / 5 | 8 / 8 | 7 / 8 |
| emoji per 1000 words (p90) | 0 (0.4) | 63.4 (98.2) | 27.7 (64) | 35.1 (63.1) | 0 (74.2) |
| bold per 1000 | 38.1 | 89.5 | 72.9 | 26.7 | 0 |
| "!" per 1000 (p90) | 1.3 (6.1) | 2.3 (11) | 0 (12) | 0 (29.4) | 0 (39) |
| "?" per 1000 | 4.4 | 3.1 | 0 | 0 | 0 |
| plural address per 1000 | 20.7 | 27.8 | 36.0 | 16.1 | 32.3 |
| masculine singular per 1000 | 2.5 | 0 | 0 | 0 | 0 |
| "we" per 1000 | 1.9 | 6.4 | 10.3 | 0 | 0 |
| lines ending in ":" per 1000 | 3.5 | 11.8 | 10.4 | 0 | 0 |

E-mail = the site in short bold lines with emoji, more "we", a colon before each list. Ads' "!" is in 2024-2025 ads.

## 11. Do not copy

- **The banned claims.** None of the five (ריפוי מלא, מוכח מדעית, תוצאות מוכחות, מרפא את, במקום תרופות) appears in any
  e-mail, WhatsApp text or ad. Their relatives do, and are banned the same way: «תכנית מוכחת ומדויקת לניקוי רעלים
  והתחדשות טבעית של הגוף» (2 e-mails, May 2026); «רק עקרונות מוכחים, מבוססי מדע ותוצאות בשטח.» (WhatsApp); «שיטה מדעית
  מוכחת, שהופכת את הגוף שלכם למכונת שריפת שומן אמיתית» and «שיטת גופנפש שהוכיחה עצמה מעל 50 שנים בכל רחבי העולם!»
  (ads, 2025); «למנוע מחלות.» (4 blood-type ads, 2024).
- **Outcome and disease promises**: «בהתערבות נכונה תמנעו מהמטופל שלכם גורל של מחלת לב, סוכרת או סרטן.» (WhatsApp);
  «חרדות עקשניות מגיל 13 שנפתרו רק כשקולפה שכבת הטראומה.»; «תוך חודשיים 👈 ירידה משמעותית בתדירות ההתקפים.»; «כך
  שהגוף כולו יוכל לחזור לאיזון ולהחלים.»; «ריפוי טראומה חייב להתרחש בתוך קשר.» "ריפוי" appears in 17 e-mails;
  course names (התשאול המרפא, כוח התודעה המרפאה) stay as they are.
- **Unverified numbers**: «900 מטפלים כבר השתתפו בהדרכה!!!», «מעל 180 מטפלים השתתפו!», «40 שנות קליניקה, 10,000 מטופלים,
  ומנטורית לדור של מטפלים», «זאת המציאות של 95% מהאנשים שהיו בוובינר אתמול.», «מערכת שעבדה על אלפי אנשים לפניכם»,
  «שכבר שינתה את חייהם של מאות משתתפים בשנים האחרונות», a detox ad's «שהכשירה למעלה מ 15,000 מטפלים ברפואה משלימה
  בישראל עד היום». Prevalence figures (one in three with fatty liver, 65% of patients are women) need a source in the facts.
- **The hard-sell register** of the May 2026 detox e-mails to the public (465-663 words, signed by Noni): «העלות של לא
  להצטרף = היא עוד שנה של אותה תחושה בדיוק.», «אל תחכו לזעקה», a testimonial story with initials, "בלי מכירה" inside a
  sales e-mail; «הנחה מטורפת של 2350 ₪» ("מטורפת" in 5 e-mails); the ad «הרשמו להדרכה חסרת צנזורה שתנפץ לכם כל מיתוס
  שהכרתם».
- **Digs at doctors**: «ואלה שכן, יצאו מהרופא עם "יש לך קצת כבד שומני, תוריד במשקל".», «בשלב המוקדם גם לרפואה
  הקונבנציונלית אין מה להציע.» Name the gap in the training, not in medicine (`voice.md` rule 14). **Privacy**:
  clinical e-mails sometimes name the person beside the case; give age, sex and findings only.
- **Address slips**: masculine singular in 39 e-mails («עד הערב היית מטפל 👈 מהיום אתה מטפל מוביל»), slash forms in 7
  («איזה כיף שאת/ה איתנו!»), feminine plural (שלכן, אתכן) in 5 (4 of them clinical). Write the plural.
- **Typing slips**: a comma typed first for right-to-left («,נתראה בוובינר», 9 e-mails), a leading "?" or ":" in subjects
  («?כמה מטופלים נשרו לכם החודש», «: ביום ראשון נפגשים  כל מה שצריך לדעת מראש») and headers («!פתחנו את החדר»); a
  swapped title «הקלטת הוובינר "רק לא בטן" מחכה לכם»; «זאת לא הגזמ ה.», «בכבבד שומני», «ובינר חינמי - לחיות נכון לפי
  סוג הדם שלך.», «ראינו שהענייינת», «תודה על התעניינונתך בבהשתלמות קלינית», «כסאת שבדרך כלל רואים רק בקורסים בתשלום»;
  glued merge tags «שלום[שם פרטי],»; spaces inside quotes («" הגוף מדבר בשפת התסמינים "») and before punctuation;
  "להרשם" in 16 e-mails (write להירשם), "תאורטי" (תיאורטי), "סיסמא" (סיסמה), "לצפיה" beside "לצפייה" (write לצפייה),
  five spellings of WhatsApp (write וואטסאפ). Quote marks: straight " 693 times, ״ 159, curly 123; one kind per text.
- **Export leftovers**: doubled button labels, empty `[כפתור:` lines, five subjects with a line break in them, and
  «ערוך · יום אחד» (Facebook's own label) at the end of two ads.

## 12. Templates

Placeholders in angle brackets, " / " = a new line, [ ] = a button; the order is the real one; `voice.md` applies.

```
INVITATION E-MAIL   subject: <hook question or case> | <DD.MM>   preview: <the angle, one line>
<שם הוובינר> / מטפלים יקרים,  (or: שלום [שם פרטי],)
<clinic moment, 3-6 one-line paragraphs> / <לא כי ... / לא כי ... / אלא כי ...>
בוובינר <שם הוובינר> נלמד:   ✔ <gain>  (3-5 lines, one gain each)
זה לא וובינר תיאורטי. <what is practical about it>
📅 <weekday> | <DD.MM.YY> | <HH:MM> | בזום  /  ללא עלות | מיועד למטפלים בלבד | <recording policy>
[שמרו לי מקום בוובינר ←]
<שם המרצה>, <credential and role> / נתראה בוובינר, / <signer> / [<topic WhatsApp group> ←]
```

```
REMINDER   subject: מחר נפגשים בזום | <title>  ·  הערב ב-<HH:MM> | <title>  ·  מתחילים בעוד שעה
<title> / שלום [שם פרטי],
<מחר / היום ב-HH:MM / בעוד שעה> נפגשים <להדרכה>: "<full title>"
<1-3 notes: on time · recording policy · bring a case, paper and pen · length>
📅 <weekday> | <DD.MM.YY> | <HH:MM> | בזום   [כניסה לוובינר בזום ←]
מומלץ להתחבר כמה דקות לפני תחילת ההדרכה. / נתראה <מחר / הערב>, <signer>
```

```
RECORDING AND OFFER   subject: הקלטת "<title>" מחכה לך   preview: זמינה עד <DD.MM.YY>
שלום [שם פרטי], / אנו שמחים לשלוח לכם גישה להקלטת <הוובינר>: "<title>"
<for whom: participated / missed / left in the middle> / ההקלטה זמינה לצפייה עד <DD.MM.YY>.
<the main idea of the evening, 2-3 lines>   [לצפייה בהקלטה ←]
<the offer, one line> / במקום <X> ₪ / עכשיו <Y> ₪ / או <N> תשלומים של <Z> ₪ / עד <DD.MM.YY>
[לקביעת שיחת התאמה ←] / מחכים לשמוע מכם, / צוות טבע קלאב
```

```
NEWSLETTER   subject: <theme of the month> | ניוזלטר <month>
# ניוזלטר <month> / <clinical thought, 100-150 words, label: נקודה קלינית למחשבה>
תקציר פעילות החודש: 🌟 <event> ⬅ <one-line angle>  (one line per event)
### <הרצאת החודש | וובינר מקצועי למטפלים> / <title> / עם <lecturer> / <one line> / <weekday> | <DD.MM.YY> | <HH:MM> / [button]
<clinical discussions, one block each with a join button>  <VIP block last>
<closing paragraph> / בחרו את הפעילות המתאימה לכם, סמנו ביומנים, והצטרפו. / בברכת חודש פורה, / צוות מועדון המטפלים הישראלי
```

```
REGISTRATION CONFIRMATION (automated)   subject: נרשמת בהצלחה לוובינר <title>
אישור הרשמה לוובינר מקצועי / <title> / בהנחיית <lecturer> / ההרשמה הושלמה בהצלחה!
<what we will deal with, 2-3 lines> / שמרו ביומן: <weekday> | <DD.MM.YY> | <HH:MM> | בזום | ללא עלות
הקישור לכניסה יישלח אליכם סמוך למועד המפגש. / [<topic WhatsApp group> ←] / מחכים לפגוש אתכם, <lecturer> וצוות טבע קלאב
```

```
WHATSAPP (reminder, or clinical discussion with the case)
## <event + when, under 8 words>
📅 <weekday> <DD.MM.YY> | ⏰ <HH:MM> | בזום
<1-3 lines: the case (age, sex, findings) or the one thing they will get> / <one ask> / <signer> 🌿
[button, 2-5 words: קישור ישיר לזום / לכניסה לדיון הקליני / לוחצים כאן ונרשמים למפגש]
```

```
META AD (therapists)   headline: <event>: <promise, under 8 words>   CTA: SIGN_UP or LEARN_MORE
<hook: question or shared clinic moment> / <2-3 short lines: the real reason, no blame on the therapist>
בוובינר <title> עם <lecturer>, <one-line credential>:   ✔️ <gain> (three lines)
📅 <weekday> <DD.MM> | <HH:MM> | בזום / הדרכה למטפלים בלבד | ללא עלות | מקומות מוגבלים / <registration line> 👇
```
