"""Measures of a Hebrew text, shared by stats.py (the corpus) and check_voice.py (a draft), so both count the same way.
Quoted lines ('> ', graduates' testimonials) and buttons are measured apart from the club's own prose."""
import re

HEB = re.compile(r'[֐-׿]+')
LATIN = re.compile(r'\b[A-Za-z]{2,}\b')
EMOJI = re.compile('[\U0001F300-\U0001FAFF☀-➿⭐✅✔✨]')
SENT_END = re.compile(r'(?<=[.!?…])\s+|\n')

# Ways of addressing the reader. Counted on whole words.
ADDRESS = {
    'plural': r'אתם|לכם|אתכם|שלכם|בשבילכם|עבורכם|מכם|אליכם|תוכלו|תלמדו|תקבלו|תצאו|תרכשו|תדעו|תגלו|הצטרפו|לחצו|הירשמו|'
              r'בואו|גלו|למדו|שימו|דמיינו|קחו|היכנסו|שלחו|השאירו|הבטיחו|מוזמנים|מוזמנות|יקרים',
    'masc_sing': r'אתה|לך|שלך|אותך|תוכל|תלמד|תקבל|הצטרף|לחץ|הירשם|בוא|גלה|מוזמן|יקר',
    'slash': r'\w+/ות|\w+/ה|\w+/ים|\w+\(ות\)|\w+\(ה\)',
}
ADDRESS = {k: re.compile(r'(?<![֐-׿])(?:' + v + r')(?![֐-׿])') for k, v in ADDRESS.items()}
WE = re.compile(r'(?<![֐-׿])(?:אנחנו|אנו|שלנו|אצלנו|איתנו|לנו|נלמד|נכיר|נבין|נצלול|נעבור)(?![֐-׿])')
FIRST_SING = re.compile(r'(?<![֐-׿])(?:אני|לי|שלי|אותי)(?![֐-׿])')


def split(text):
    """Return (prose lines, quoted lines, buttons, headings) from corpus or draft text."""
    prose, quoted, buttons, heads = [], [], [], []
    body = re.sub(r'^---\n.*?\n---\n', '', text, flags=re.S)
    for ln in body.split('\n'):
        ln = ln.strip()
        if not ln:
            continue
        for b in re.findall(r'\[כפתור: ([^\]]+)\]', ln):
            buttons.append(b.strip())
        ln = re.sub(r'\[כפתור: [^\]]+\]', '', ln).strip()
        if not ln:
            continue
        if re.match(r'(subject|preview):', ln):     # a draft e-mail's subject and preview lines: copy, measured as headings
            heads.append(ln.split(':', 1)[1].strip())
        elif ln.startswith('>'):
            quoted.append(ln.lstrip('> ').strip())
        elif ln.startswith('#'):
            heads.append(ln.lstrip('# ').strip())
        else:
            prose.append(re.sub(r'^[-*]\s+', '', ln))
    return prose, quoted, buttons, heads


def sentences(lines):
    out = []
    for ln in lines:
        for s in SENT_END.split(ln.replace('**', '')):
            if len(HEB.findall(s)) >= 2:
                out.append(s.strip())
    return out


def measure(text):
    prose, quoted, buttons, heads = split(text)
    own = prose + heads
    joined = '\n'.join(own)
    plain = joined.replace('**', '')
    w = max(1, len(HEB.findall(plain)))
    sents = sentences(prose)
    slen = sorted(len(HEB.findall(s)) for s in sents) or [0]
    addr = {k: len(r.findall(plain)) for k, r in ADDRESS.items()}
    lines_w = [len(HEB.findall(l)) for l in prose] or [0]
    return {
        'words': w,
        'sentences': len(sents),
        'sent_len_median': slen[len(slen) // 2],
        'sent_len_mean': round(sum(slen) / len(slen), 1),
        'line_len_median': sorted(lines_w)[len(lines_w) // 2],
        'per_1000': {
            'exclaim': round(1000 * plain.count('!') / w, 1),
            'question': round(1000 * plain.count('?') / w, 1),
            'ellipsis': round(1000 * (plain.count('...') + plain.count('…')) / w, 1),
            'emoji': round(1000 * len(EMOJI.findall(plain)) / w, 1),
            'latin': round(1000 * len(LATIN.findall(plain)) / w, 1),
            'bold': round(1000 * joined.count('**') / 2 / w, 1),
            'en_dash': round(1000 * plain.count(' – ') / w, 1),
            'hyphen_dash': round(1000 * plain.count(' - ') / w, 1),
            'colon_line_end': round(1000 * sum(1 for l in own if l.rstrip('* ').endswith(':')) / w, 1),
            'we': round(1000 * len(WE.findall(plain)) / w, 1),
            'first_sing': round(1000 * len(FIRST_SING.findall(plain)) / w, 1),
            **{f'addr_{k}': round(1000 * v / w, 1) for k, v in addr.items()},
        },
        'quote_marks': {'gershayim': plain.count('״'), 'ascii': plain.count('"'), 'curly': plain.count('“') + plain.count('”')},
        'headings': len(heads),
        'bullets': sum(1 for l in text.split('\n') if re.match(r'\s*[-*]\s', l)),
        'buttons': buttons,
        'quoted_lines': len(quoted),
    }
