---
name: teva-club-copy
description: Writes Hebrew copy for Teva Club (טבע קלאב, מועדון המטפלים הישראלי) exactly in the club's own voice - course landing pages, webinar registration pages, club membership pages, catalog cards, course titles and descriptions, buttons, newsletters and e-mails, webinar reminders and follow-ups, WhatsApp messages and Meta ads. Built from every public page of the academy site (academy.tevaclub.co.il) and from the club's own sent e-mails, WhatsApp campaigns and ads; every draft is measured against real texts of its own kind (scripts/check_voice.py) and shown blind beside them (scripts/jury.py). Starts by asking what is being written and from which facts. Use when asked for any text for Teva Club - "תכתוב כמו טבע קלאב", "קופי לטבע קלאב", "דף נחיתה לקורס", "דף לוובינר", "תיאור קורס", "כרטיס לקטלוג", "ניוזלטר", "מייל לחברי המועדון", "תזכורת לוובינר", "הודעת ווטסאפ למטפלים", "מודעה לטבע קלאב" - or asks whether a text sounds like them.
---

# Teva Club copy

Writes new Hebrew text that a reader cannot tell apart from the club's own. The voice is not described from memory:
it is read from the club's real texts (the corpus: the academy site, and the e-mails, WhatsApp campaigns and ads the
club sent), measured in code, and every draft is checked against the numbers of its own kind of text and then shown
blind, beside real excerpts of that kind, to a fresh reader.

`SKILL` below is the folder that holds this SKILL.md; run the scripts from it (`python3 $SKILL/scripts/...`).

## Boundaries

- **Voice and structure come from here; facts never do.** Every name, number, date, price, hour count, lecturer
  credential and testimonial comes from a source: the product's own page (`examples.py show`),
  or what the user gives. A missing fact is written as **חסר** and asked once at the end, never filled in.
  `check_voice.py --facts` fails any number that is not in the facts.
- **The club's rules win over its old texts.** No healing promises and no "proven" (the Ministry of Health warned a
  competing college in 2022), even where an old page or ad still says "תוצאות מוכחות" or "ריפוי מלא". Numbers that
  differ between the club's own materials ("15,000 מטפלים", years of experience, software value) are used only with
  the user's yes. Names exactly as the club writes them (דבורי גתי יוסף, קרן חן, טבע קלאב). `references/voice.md` and
  `references/channels.md` list what not to copy.
- **Testimonials are never written.** Only exact quotes from the club's texts or from the user, with the person's
  name as shown.
- **Nothing is published or sent here.** The text goes to the user, who sends or publishes it.

## STEP 0 - What are we writing (always first)

1. **The format.** Each has real texts of its own kind in the corpus, and its own numbers in the gate:
   - On the site (builds in `references/page-types.md` and `references/short-formats.md`): course landing page
     (`landing`) · webinar registration page (`webinar`) · club/membership page (`club`) · catalog card, title,
     blurb (`category`) · course-page description (`lms_course`) · a section rewrite · buttons.
   - Outside the site (`references/channels.md`): newsletter, webinar invitation, reminder, post-webinar follow-up or
     course offer by e-mail (`email`) · registration confirmation or automated follow-up (`email_auto`) · WhatsApp
     campaign message (`whatsapp`) · Meta ad (`ad`). These run hotter than the site: short lines, emoji in most
     e-mails, a greeting by first name, "לחצו כאן" on a button in 154 of 190 e-mails. Model them on their own kind,
     never on the site pages.
   - Something the club has never sent (a post, an SMS): the voice rules apply and the closest kind is the model.
2. **The register.** One voice, several temperatures (`references/voice.md`, "The registers"; WordPress author ids
   are in the corpus):
   - **Classic** (author 741, the 2026 course pages, build A): long sales pages, a "## לחצו כאן ו..." line over every
     button, first-person buttons with "!", bold fragments in almost every paragraph. Default for course pages.
   - **Late** (author 741, the 2026 webinars, cleansing, community): calm, inclusive "אנחנו", no "!" in prose, little
     bold. Default for webinar pages and anything near medical decisions.
   - **New** (author 1027, only `landing/bach-trauma.md` and `webinar/bach-trauma-webinar.md`): literary and
     clinical, scenes before claims, states the method's limits. For the Bach line and emotional or trauma topics.
   - **E-mail, WhatsApp, ad**: their own register, described in `references/channels.md`; within it, the newest
     texts on the same product are the closest model (`examples.py list --type email` is sorted by date in the name).
   - Never the Rav Messer pages (old, the strongest claims).
   If it is not clear, ask the user and show each option as two real lines from the corpus
   (`examples.py show herbs`, `show webinar-healling-questioning`, `show bach-trauma`), not as a description.
3. **The facts.** Which product, which lecturer, which dates and prices, and where they come from. Ask only for
   what is missing and matters, in one question.

## STEP 1 - The facts sheet

Make a work folder for this text and write `facts.md` there:
one fact per line, each with its source (URL, file, or "the user, <date>"). Start from the product's page if it
exists (`python3 $SKILL/scripts/examples.py find <topic words>` then `show <slug>`), and for an e-mail also the
club's last e-mails on the same product (`find <topic> --type email`), then the user's brief. Prices on the site are
drawn by JavaScript, so the corpus shows "₪" without the number: take prices from the user or the club's own
e-mails, never from memory. Mark gaps as **חסר**.

## STEP 2 - Read the real thing before writing (never write from memory of the voice)

```bash
python3 $SKILL/scripts/examples.py list --type landing            # the catalog (also webinar, club, category, lms_course,
                                                                  #   email, email_auto, whatsapp, ad)
python3 $SKILL/scripts/examples.py find "<topic>" "<lecturer>"     # the closest texts, any kind
python3 $SKILL/scripts/examples.py find "<topic>" --type email     # the club's e-mails on the topic
python3 $SKILL/scripts/examples.py outline herbs                   # a text's skeleton: headings and buttons in order
python3 $SKILL/scripts/examples.py show <slug>                     # the whole text (an e-mail shows its subject and preview)
python3 $SKILL/scripts/examples.py sections "למי" --type landing --n 6   # one section across pages
```

Read two or three whole texts of the same kind and register, closest in topic and newest. For a page, read every
section you are about to write on at least three pages (`sections`). Then read `references/voice.md` (the core
rules and the registers), the build of the format (`references/page-types.md`, `references/short-formats.md`, or
for e-mail, WhatsApp and ads `references/channels.md`), and `references/lexicon.json`: the site's real buttons,
headings and recurring phrases with page counts, and under `channels` the real first lines, closing lines, buttons
and every e-mail subject and preview. Lift structures and moves, not sentences: a new text reuses their shapes with
the new product's facts.

## STEP 3 - Write

**Who writes the draft:** GPT or Gemini, through the Teva Club connector's `write_copy` tool, not you. Put into one brief everything the writer needs, because it sees nothing else: what is being written and for which channel, the facts sheet, the rules that apply (from `references/voice.md`, and for an e-mail, message or ad `references/channels.md`), the format conventions below, and the two or three real texts you read in STEP 2 in full. Call it with `model` "gpt" or "gemini": ask the user which the first time in a chat, and offer the other one when they want another version. Save the answer as `draft.md`, then go on to the gate. Fix only lines that break a rule or a fact, and tell the user which lines you changed. If the connector is not available, say so and write the draft yourself.

Write the draft to `draft.md` in the work folder, in the corpus conventions so the checks can read it:
`#`/`##`/`###` headings, `**bold**` as they bold, `[כפתור: text]` for a button, `> ` for a testimonial line,
`- ` for bullets, `[שם פרטי]` for the first-name merge tag. An e-mail starts with two lines, `subject: ...` and
`preview: ...`. Keep the rules that matter most open while writing (`references/voice.md`, "The rules", and for an
e-mail, message or ad `references/channels.md`).

## STEP 4 - The gate

```bash
python3 $SKILL/scripts/check_voice.py draft.md --type landing --facts facts.md
```

`--type` is the kind of text: landing, webinar, club, category, lms_course, email, email_auto, whatsapp or ad. The
draft is compared with the real texts of that kind. **FAIL** lists exactly what breaks the voice or the facts (a
phrase the club never uses, a number not in the facts, singular "אתה", English words, emoji beyond the most the club
uses in that kind of text, sentences longer than any of theirs, a claim the club may not make). Fix only those
lines and run it again until PASS. **warn** lines are fixed unless there is a reason, which you tell the user.

## STEP 5 - The blind test (pages, sections, e-mails and long messages; skip for a button, a title or a card)

```bash
python3 $SKILL/scripts/jury.py make draft.md --type landing --out <work>/jury --seed 1
```

`--type` as in the gate, so an e-mail is shown among real e-mails; `--since YYYY-MM-DD` keeps the real excerpts to
the same period (e-mails, WhatsApp, ads), `--like slug,slug` to texts of the same register. Copy `packet.md` alone into a new empty folder (never the folder with `key.json`), then
spawn a fresh subagent (general-purpose) whose whole prompt is: read exactly that one file, open nothing else, follow
its instructions, reply with the JSON only. No brief, no draft file name, nothing from this conversation. Save its
reply to `<work>/jury/answer.json`, then
`python3 $SKILL/scripts/jury.py score <work>/jury/key.json <work>/jury/answer.json`.
**FAIL** (it picked the draft with confidence ≥ 0.6) → fix the lines its "tells" quote, nothing else, rerun the gate,
and make a new packet with another `--seed`. At most three rounds; after that stop and tell the user what still gives
it away. Its "tells" are worth reading even on a PASS.
Where no fresh subagent can be started (a chat without subagents), skip this step and say so when delivering: the gate alone checked the draft.

## STEP 6 - Deliver

Give the user the text in the chat, in Hebrew (for an e-mail: subject, preview, body), then one line: gate verdict,
jury verdict, and the **חסר** list. The work folder keeps `facts.md`, `draft.md` and `jury/`. Nothing is sent or
published.

## STEP 7 - Feedback to the skill (whenever the user changes the text)

The skill is refined from what its users change, so every correction is worth one short note.
- **When:** the user corrects a line of the draft for its voice, wording, structure or a rule (not a fact that was simply missing), or pastes back the version they actually sent.
- **The note**, in Hebrew: the kind of text (`--type`), the line as written, the line as the user changed it, and why in the user's words. If the why is not clear, ask once. No names, phones or details of patients or members.
- **Show the note and ask whether to send it.** On a yes, send it with the Teva Club connector's `send_feedback` tool (kind, written, corrected, why) and tell the user it was sent.
- If the connector is not available or fails, put the note at the end of your reply under the heading `📝 פידבק לסקיל`, so it can be found later.
- One note for each correction; several corrections in one text can go in one note. Never change this skill's own files: the next version comes with the update.

## Gotchas (each one cost a run)

- **E-mails are not site pages.** The first worked e-mail was modelled on the site and passed; against the club's own
  e-mails its sentences were longer than most of theirs and its greeting was one they used in 2 of 190 e-mails. Their
  e-mails open with «שלום [שם פרטי]», run one short line per paragraph and use emoji in most of them (median 63 per
  1000 words; the site 0). Always `--type email` for an e-mail, in the gate and the jury.
- **The footer and service block are the template's.** Lines found in most e-mails (`corpus/_shared_email.md`: the
  phone menu, "בכל דרך, בכל מקום", the sender's address) are added by the e-mail template; a new e-mail body does not
  repeat them.
- **Some WhatsApp texts lost their line breaks at the source** and were re-broken by code: read their line breaks as
  approximate.
- **Every category page renders the whole catalog.** Removing lines shared between pages wiped all the cards;
  `clean.py` keeps each card on the first page that shows it.
- **Lines repeated on every landing page are voice, not chrome** ("מועדון המטפלים הישראלי ״טבע קלאב״ – ..."). Only
  templated types (LMS course box, WooCommerce reviews, the members-only notice) and site-wide lines lose them.
- **The lessons are videos.** Of 1,634 lessons, 964 are Spotlightr videos and 2 have written text (in
  `corpus/lesson/`); the teaching is spoken, in the lecturers' voice, not the club's.
- **Testimonial lines on the site are quoted with `> `** so the numbers measure the club's prose, not the graduates'.
- **What gave a draft away in the blind test** (the Bach e-mail, round 1): a line lifted almost word for word from
  the real page, the page's tagline reused as a sign-off, a button mixing two styles (brackets and "←"), a scene cut
  into too-neat staccato followed by a tidy moral, and two date formats. Lift shapes, not sentences; pick one button
  style; keep one date format.
- **Generic-sounding words are not automatically foreign.** "מסע", "עוצמתי", "ייחודי", "הוליסטי" appear on 20-50
  of their pages. `lexicon.json` → `phrase_check` says which phrases they use (on the site, and per kind under
  `by_type`) and which they never do; only the never-used ones are banned.

## Files

- `corpus/` - the club's texts, one file per text: the site by page type, and `email/`, `email_auto/`, `whatsapp/`,
  `ad/` (`index.json`: url, type, date, words, and each left-out text with its reason; `_shared*.md`: template lines)
- `references/voice.md` - the voice: core rules, registers, vocabulary, what not to copy, each rule with real quotes
- `references/channels.md` - e-mails, automated e-mails, WhatsApp and ads: kinds, subjects, openings, buttons, templates
- `references/page-types.md` - the build of each site page type, section by section, with real headings and CTAs
- `references/short-formats.md` - catalog cards, titles, subtitles, course descriptions, buttons
- `references/stats.json`, `references/lexicon.json` - the measured numbers per kind, buttons, headings, phrases,
  and the channels' first lines, closings, buttons and subjects (built by code)
- `scripts/examples.py` (read), `scripts/check_voice.py` and `scripts/jury.py` (check), `scripts/textstats.py` (shared)
- `tests/generic/` - texts in generic AI Hebrew that the gate must reject
- `examples/` - worked examples: facts, draft, gate and jury results
