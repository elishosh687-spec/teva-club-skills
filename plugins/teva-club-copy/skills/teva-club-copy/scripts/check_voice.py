"""The gate for a draft written in Teva Club's voice. Measures the draft the same way the corpus was measured
(textstats.py) and compares it with the club's real texts (references/stats.json, lexicon.json): the academy pages for
the site's formats, and for email, email_auto, whatsapp and ad the club's own e-mails, WhatsApp campaigns and ads, which
run hotter than the site (short lines, emoji in most e-mails).

FAIL (the draft is not delivered):
  - a claim the club may not make (healing promises, "proven"), or a phrase generic AI copy uses and the site never does
  - a number that is not in the facts given with --facts (prices, hours, dates, "15,000 therapists": only what a source says)
  - English words where the site writes Hebrew, or emoji in the club's own prose beyond what the site uses
  - addressing the reader in the singular ("אתה") where the site speaks to "אתם"
  - sentences longer than any of the real texts of the kind (median above their maximum)
WARN (fix unless there is a reason): buttons not in the reader's first-person voice the site uses, a landing page without
  the "לחצו כאן ו..." line over its buttons, sentences or exclamation marks beyond most of the site's pages.
From the Rav Messer archive (14/12/2026, references/gate_rules.json): FAIL on "מוכח/הוכח" and "סוד/סודות"; WARN on an
  e-mail subject with a question, "אחרון/נותרו" or a price, and on an e-mail body longer than the club's long e-mails.
--type sms: an SMS, measured as a WhatsApp message plus its own rules (at most 201 characters, no emoji, the opt-out line).
Every FAIL and WARN prints a fix line (תיקון) with a before/after example from references/gate_rules.json.

Usage: python3 check_voice.py DRAFT.md [--type landing|webinar|club|category|lms_course|email|email_auto|whatsapp|ad|sms]
                              [--facts FILE ...] [--json]
Draft conventions: '#' headings, '[כפתור: text]' buttons, '> ' lines for testimonials (quoted, not measured)."""
import argparse, json, os, re, sys
import textstats

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(SKILL, 'references')
SITE_TYPES = {'landing', 'webinar', 'club', 'category', 'lms_course', 'home'}
CHANNEL_TYPES = {'email', 'email_auto', 'whatsapp', 'ad', 'sms'}   # measured on the club's own texts of that kind (sms: as whatsapp)

# From context/product-marketing-context.md ("ניסוחים שאסור להשתמש בהם"): the Ministry of Health warned a competing
# college in 2022. These stay banned even where an old academy page still has them.
CLAIMS = ['ריפוי מלא', 'מוכח מדעית', 'מוכחת מדעית', 'מוכחים מדעית', 'שיטה מדעית מוכחת', 'תוצאות מוכחות', 'מרפא את',
          'מרפאה את', 'נרפא', 'תרפאו', 'מבטיחים ריפוי', 'ריפוי מובטח', 'הבטחת ריפוי', 'במקום טיפול רפואי', 'במקום תרופות']
# Catalog cards and course-page descriptions are measured per blurb, not against the long pages.
CARD_TYPES = {'category', 'lms_course'}
CARD_MAX = 45
# Small numbers that are words of the language, not facts ("שלב 1", "4-6 צמחים" still need a source).
FREE_NUMBERS = {'1', '2', '24/7'}


def numbers(text):
    t = text.replace('**', '')
    found = re.findall(r'\d[\d,.:/]*\d|\d', t)
    return [n.rstrip('.,') for n in found]


def norm_num(n):
    return n.replace(',', '')


RULES = json.load(open(os.path.join(REF, 'gate_rules.json'), encoding='utf-8'))


def subject_of(text):
    m = re.search(r'^subject:\s*(.*)$', text, re.M)
    return m.group(1).strip() if m else ''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('draft')
    ap.add_argument('--type', default='landing')
    ap.add_argument('--facts', nargs='*', default=[])
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--voice-only', action='store_true', help='skip the claims and numbers rules (to test the voice rules on real pages)')
    a = ap.parse_args()
    kind = a.type
    if a.type == 'sms':          # the club never kept SMS texts with stats: measured as its closest kind, WhatsApp
        a.type = 'whatsapp'

    text = open(a.draft, encoding='utf-8').read()
    stats = json.load(open(os.path.join(REF, 'stats.json'), encoding='utf-8'))
    lex = json.load(open(os.path.join(REF, 'lexicon.json'), encoding='utf-8'))
    base = stats['types'].get(a.type) if a.type in SITE_TYPES and stats['types'].get(a.type, {}).get('pages', 0) >= 4 \
        else stats['types']['voice']
    voice = stats['types']['voice']
    # the limits: the site's pages, or for an e-mail, message or ad the club's own texts of that kind
    own = stats['types'].get(a.type, {})
    if a.type in CHANNEL_TYPES and own.get('pages', 0) >= 10:
        base = voice = own
        where = {'email': 'e-mails', 'email_auto': 'automated e-mails', 'whatsapp': 'WhatsApp messages', 'ad': 'ads'}[a.type]
    else:
        where = 'pages'
    m = textstats.measure(text)
    pr = m['per_1000']
    plain = text.replace('**', '')
    fails, warns = [], []
    rule_of = {}            # message -> rule id, for the fix line

    def fail(rule, msg):
        fails.append(msg); rule_of[msg] = rule

    def warn(rule, msg):
        warns.append(msg); rule_of[msg] = rule

    facts_text = ' '.join(open(f, encoding='utf-8').read() for f in a.facts).replace('**', '')

    # 1. claims and generic-AI phrases
    for c in ([] if a.voice_only else CLAIMS):
        if c in plain:
            fail('claim', f'claim the club may not make: "{c}"')
    if not a.voice_only:
        for rule, row in RULES['banned'].items():
            hit = re.search(row['pattern'], plain)
            if hit:
                fail(rule, f'"{hit.group(0)}": {row["why"]}')
    for ph, row in lex['phrase_check'].items():
        in_kind = row.get('by_type', {}).get(a.type, 0)
        if row['pages'] == 0 and not in_kind and ph in plain:
            fail('generic', f'"{ph}" never appears on the {row["of"]} academy pages' + (f' or in their {where}' if where != 'pages' else '')
                         + '; it is generic copy, not theirs')

    # 2. numbers must come from the facts
    if not a.voice_only and (a.facts or numbers(plain)):
        src_nums = {norm_num(n) for n in numbers(facts_text)}
        # a date may be cut short in the draft ("30.11" from "30.11.2026"): 4+ characters inside a facts number pass
        known = lambda n: norm_num(n) in src_nums or (len(n) >= 4 and any(norm_num(n) in t for t in src_nums))
        missing = sorted({n for n in numbers(plain) if not known(n) and n not in FREE_NUMBERS})
        if missing:
            fail('numbers', f'numbers not found in the facts ({", ".join(a.facts) or "no --facts given"}): {", ".join(missing[:12])}')

    # a house rule, not the voice (17/11/2026, on the lab-tests webinar ads and confirmation e-mail: "לא אוהב הרבה אימוגיז
    # זה קהל מבוגר"): stricter than the club's own e-mails and ads, on purpose, so --voice-only (real texts) skips it
    if not a.voice_only and a.type in ('email', 'email_auto', 'whatsapp', 'ad') and kind != 'sms':
        emo = re.compile('[\U0001F300-\U0001FAFF☀-➿⭐✅✔✨▪▫◾◽]')
        n_emo = len(emo.findall(text))
        led = [l.strip()[:30] for l in text.splitlines() if emo.match(l.strip().lstrip('-* '))]
        if n_emo > 2 or len(led) > 1:   # one line may open with one (📅 on the date line, the option chosen 17/11/2026)
            fail('emoji_house', f"{n_emo} emoji{', ' + str(len(led)) + ' lines start with one (' + led[0] + ')' if led else ''}; "
                         f"house rule 17/11/2026: an older audience, at most 2 emoji in the text (📅 on the date line, 👇 before the button) and none as bullets (use •)")

    # 3. language and address
    if m['words'] >= 60:
        known = set(re.findall(r'[A-Za-z]{2,}', facts_text))      # names from the facts (doTERRA, BFRP, Keto Next) are fine
        lat = [w for w in textstats.LATIN.findall('\n'.join(textstats.split(text)[0] + textstats.split(text)[3])) if w not in known]
        lat_rate = round(1000 * len(lat) / m['words'], 1)
        if lat_rate > voice['latin_per_1000']['max']:
            fail('english', f"English words {lat_rate}/1000 words ({', '.join(sorted(set(lat))[:6])}); their {where}: up to {voice['latin_per_1000']['max']}")
        elif lat_rate > voice['latin_per_1000']['p90']:
            warn('english', f"English words {lat_rate}/1000 ({', '.join(sorted(set(lat))[:6])}); most of their {where} stay under {voice['latin_per_1000']['p90']}")
        if pr['emoji'] > voice['emoji_per_1000']['max'] + 1:
            fail('emoji_rate', f"emoji {pr['emoji']}/1000 words in the club's own text; their {where}: up to {voice['emoji_per_1000']['max']}")
        elif where != 'pages' and pr['emoji'] > voice['emoji_per_1000']['p90']:
            warn('emoji_rate', f"emoji {pr['emoji']}/1000; most of their {where} stay under {voice['emoji_per_1000']['p90']}")
        if pr['addr_masc_sing'] > voice['addr_masc_sing_per_1000']['max'] and pr['addr_masc_sing'] > pr['addr_plural']:
            fail('singular', f"addresses one reader (אתה/לך) {pr['addr_masc_sing']}/1000; their {where} speak to אתם "
                         f"({voice['addr_plural_per_1000']['median']}/1000 plural)")
        if a.type not in ('whatsapp',) and pr['addr_plural'] < voice['addr_plural_per_1000']['p10'] / 2 and m['words'] >= 150:
            warn('plural_low', f"hardly speaks to the reader (plural address {pr['addr_plural']}/1000; site median "
                         f"{voice['addr_plural_per_1000']['median']})")
        if a.type in CARD_TYPES:
            # a card blurb is one sentence of 6-45 words on the site (references/short-formats.md, 1.2): measure each blurb
            for b in textstats.split(text)[0]:
                n = len(textstats.HEB.findall(b))
                if n > CARD_MAX + 5:
                    fail('card_long', f'card blurb of {n} words; the site\'s course-card blurbs run 6-{CARD_MAX} (median 27): "{b[:40]}..."')
        elif m['sentences'] >= 5 and m['sent_len_median'] > voice['sent_len_median']['max']:
            fail('sent_long', f"sentences too long: median {m['sent_len_median']} words; their {where}: "
                         f"{voice['sent_len_median']['min']}-{voice['sent_len_median']['max']}, most {base['sent_len_median']['p10']}-{base['sent_len_median']['p90']}")
        elif m['sentences'] >= 5 and m['sent_len_median'] > base['sent_len_median']['p90'] and a.type not in CARD_TYPES:
            warn('sent_long', f"sentences longer than most of their {where} (median {m['sent_len_median']}; most "
                         f"{base['sent_len_median']['p10']}-{base['sent_len_median']['p90']})")
        if m['sentences'] >= 5 and m['sent_len_median'] < base['sent_len_median']['p10'] - 3 and a.type not in CARD_TYPES:
            warn('sent_short', f"sentences shorter than their {where} (median {m['sent_len_median']}; theirs "
                         f"{base['sent_len_median']['p10']}-{base['sent_len_median']['p90']})")
        if pr['exclaim'] > base['exclaim_per_1000']['p90'] * 1.5 + 3:
            warn('exclaim', f"exclamation marks {pr['exclaim']}/1000; their {where} up to {base['exclaim_per_1000']['p90']}")

    # 5. buttons and the line over them
    # The site's buttons speak in the reader's voice: "אני רוצה להצטרף!", "קדימה, קחו אותי להרשמה", "לי זה מתאים".
    reader = re.compile(r'(?<![\u0590-\u05FF])(אני|לי|אותי|שלי|בשבילי|צרפו|קחו|תרשמו|שריינו|הבנתי|כן|רוצה)(?![\u0590-\u05FF])|לחצו כאן|^ל\S+ על|^להרשמה|^להצטרפות|^הצטרפו|^הצטרפות')
    off = [b for b in m['buttons'] if not reader.search(b)]
    if off and where == 'pages':    # e-mail and WhatsApp buttons have their own style ("לכניסה לדיון הקליני ←"): lexicon.json channels
        warn('button_voice', f'buttons not in the reader\'s voice the site uses ("אני רוצה להצטרף!", "קדימה, קחו אותי להרשמה"): {off[:4]}')
    if a.type == 'landing' and m['buttons'] and not re.search(r'לחצו כאן', plain):
        warn('landing_click_line', 'a landing page here puts a "## לחצו כאן ו..." line over each button')
    # 154 of their 190 e-mails say "לחצו כאן" on a button or link line ("לקביעת שיחת התאמה לחצו כאן ←"); a blind reader
    # caught a draft whose buttons were all neat labels (16/11/2026)
    if a.type in ('email', 'email_auto') and m['buttons'] and not re.search(r'לי?חצו כאן', text):
        warn('email_click', 'no "לחצו כאן" on any button; most of their e-mails have one ("לקביעת שיחת התאמה לחצו כאן ←")')

    # 6. what the Rav Messer archive measured (14/12/2026): the subject line and the length of an e-mail
    if a.type in ('email', 'email_auto'):
        subj = subject_of(text)
        for rule, row in RULES['subject_warn'].items():
            if subj and re.search(row['pattern'], subj):
                warn('subject_' + rule, f'subject "{subj[:60]}": {row["why"]}' + (f' ({row["stats"]})' if row.get('stats') else ''))
        body = re.sub(r'^(subject|preview):.*$', '', text, flags=re.M)
        n_body = len(textstats.HEB.findall(body))
        limit = RULES['email_body_words'][a.type]
        if n_body > limit:
            eb = RULES['email_body_words']
            warn('body_long', f'{n_body} words in the body (up to {limit}); {eb["why"]}' + (f' ({eb["stats"]})' if eb.get('stats') else ''))

        # every line of their e-mails is a paragraph of its own (181 of 181 e-mails of 2026, 19 of 19 automatic ones)
        glued = []
        for block in re.split(r'\n\s*\n', re.sub(r'<!--.*?-->', '', body, flags=re.S)):
            ls = [l.strip() for l in block.split('\n') if l.strip() and not re.match(r'\s*([-•*]|\d+\.|>|\[|#)', l)]
            if len(ls) >= 2:
                glued.append(ls[0][:40])
        if glued:
            warn('lines_glued', f'{len(glued)} blocks of lines with no blank line between them, e.g. "{glued[0]}"; '
                 'in their e-mails every line is a paragraph of its own')

    # 7. an SMS (copy/2026-11-18_sms-registrants): UCS-2 parts, no emoji, the opt-out line
    if kind == 'sms':
        sm = RULES['sms']
        body = '\n'.join(l for l in text.strip().splitlines() if not l.startswith('<!--')).strip()
        n = len(body)
        parts = 1 if n <= sm['single_chars'] else -(-n // sm['part_chars'])
        if n > sm['max_chars']:
            fail('sms_length', f'{n} characters = {parts} SMS parts; at most {sm["max_chars"]} (3 parts). {sm["why"]}')
        if re.search('[\U0001F300-\U0001FAFF☀-➿⭐✅✔✨]', body):
            fail('sms_emoji', 'emoji in an SMS')
        if sm['optout'] not in body.splitlines()[-1] if body else True:
            fail('sms_optout', 'the last line is not the opt-out line ("להסרה השיבו הסר")')
        if 'https://' in body:
            warn('sms_https', 'a link with https://')
        if re.search(RULES['subject_warn']['price']['pattern'], body) and 'פרסומת' not in body[:20]:
            warn('sms_promo', 'a price or discount without "פרסומת" at the start: an advertisement under the law')

    verdict = 'FAIL' if fails else 'PASS'
    fixes = {}
    for msg in fails + warns:
        f = RULES['fixes'].get(rule_of.get(msg, ''))
        if f:
            fixes[msg] = f
    out = {'verdict': verdict, 'type': kind, 'fixes': fixes, 'compared_with': f"{base['pages']} {where if where != 'pages' else 'pages'}", 'fails': fails, 'warns': warns,
           'draft': {k: m[k] for k in ('words', 'sentences', 'sent_len_median', 'headings', 'bullets')} | {'per_1000': pr, 'buttons': m['buttons']}}
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=1))
    else:
        print(f'{verdict}  ({kind}, {m["words"]} words, compared with {out["compared_with"]})')
        for label, msgs in (('FAIL', fails), ('warn', warns)):
            for msg in msgs:
                print(f'  {label}', msg)
                f = fixes.get(msg)
                if f:
                    print(f'       תיקון: {f["fix"]}')
                    print(f'       לפני: «{f["before"]}»')
                    print(f'       אחרי: «{f["after"]}»')
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
