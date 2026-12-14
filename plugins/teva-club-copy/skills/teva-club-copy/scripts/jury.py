"""Blind test for a draft: can a fresh reader tell it from the real academy text?

  python3 jury.py make DRAFT.md [--type landing|webinar|email|...|all] [--like slug,slug] [--since YYYY-MM-DD] [--k 3]
                    [--seed N] [--out DIR]
      writes DIR/packet.md (the draft and k real excerpts of the same type and similar length, all formatted the same,
      shuffled, labelled A, B, C...; --like keeps the real ones to pages of the draft's register) and DIR/key.json (which label is the draft). Give ONLY packet.md to a fresh subagent
      with the question in JURY_PROMPT below; it must not see the draft's file name, the brief or this conversation.
  python3 jury.py score DIR/key.json DIR/answer.json
      answer.json is the subagent's JSON reply. PASS when the jury did not pick the draft, or picked it with
      confidence under 0.6. Either way its "tells" are the fix list for the draft."""
import argparse, json, os, random, re, sys
import examples, textstats

JURY_PROMPT = """You are reviewing marketing texts in Hebrew. Several of the texts below were written by an Israeli academy
for complementary-medicine therapists (taken from its website, its e-mails, its WhatsApp messages or its ads); exactly
one was written by someone else trying to imitate it.
Read them all closely. Which one is the imitation? Look for wording, rhythm, punctuation, how the reader is addressed,
how claims and benefits are phrased, anything that would not come from the same writers. The texts may be different
formats (a page section, an email, a short blurb) and may share a topic: judge the writing itself, not the format or
the overlap in facts.
Reply with JSON only: {"pick": "<label>", "confidence": <0-1>, "tells": ["<specific thing in the imitation, quoted>", ...],
"real_signs": ["<what the real ones share that the imitation lacks>", ...]}"""


def flatten(t):
    """Same surface for every text: no front matter, no markdown marks, buttons as plain lines in brackets."""
    t = re.sub(r'^---\n.*?\n---\n', '', t, flags=re.S)
    t = re.sub(r'^(subject|preview):.*\n', '', t, flags=re.M)    # the real excerpts are bodies without their subject
    t = re.sub(r'\[כפתור: ([^\]]+)\]', r'[\1]', t)
    lines = [re.sub(r'^(#+|>|[-*])\s*', '', l.replace('**', '').strip()).strip() for l in t.split('\n')]
    return '\n'.join(l for l in lines if l)


def chunks(t, target):
    """Cut a page into consecutive pieces of about target words, on line breaks."""
    lines, out, cur, n = flatten(t).split('\n'), [], [], 0
    for l in lines:
        cur.append(l)
        n += len(textstats.HEB.findall(l))
        if n >= target:
            out.append('\n'.join(cur))
            cur, n = [], 0
    return out


def make(a):
    draft = flatten(open(a.draft, encoding='utf-8').read())
    target = max(60, len(textstats.HEB.findall(draft)))
    rng = random.Random(a.seed)
    pool = []
    keys = [k.strip() for k in (a.like or '').split(',') if k.strip()]
    for r in examples.pages(None if a.type == 'all' else a.type):
        if keys and not any(k == r['slug'] or k in r['url'] for k in keys):
            continue
        if a.since and (r.get('created') or '') < a.since:
            continue
        for c in chunks(examples.text(r), target):
            if 0.6 * target <= len(textstats.HEB.findall(c)) <= 1.6 * target:
                pool.append((r['url'], c))
    if len(pool) < a.k:
        sys.exit(f'only {len(pool)} real excerpts of type {a.type} near {target} words; use --type all or a shorter draft')
    picks = rng.sample(pool, a.k)
    items = [('draft', draft)] + [(u, c) for u, c in picks]
    rng.shuffle(items)
    labels = 'ABCDEFGH'
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, 'packet.md'), 'w', encoding='utf-8') as f:
        f.write(JURY_PROMPT + '\n\n')
        for lab, (_, txt) in zip(labels, items):
            f.write(f'===== {lab}\n{txt}\n\n')
    key = {lab: src for lab, (src, _) in zip(labels, items)}
    json.dump(key, open(os.path.join(a.out, 'key.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f"packet: {os.path.join(a.out, 'packet.md')}  ({len(items)} texts, ~{target} words each)")


def score(a):
    key = json.load(open(a.key, encoding='utf-8'))
    raw = open(a.answer, encoding='utf-8').read()
    ans = json.loads(raw[raw.find('{'):raw.rfind('}') + 1])
    draft_label = next(l for l, s in key.items() if s == 'draft')
    caught = ans.get('pick') == draft_label
    conf = float(ans.get('confidence', 1))
    verdict = 'FAIL' if caught and conf >= 0.6 else 'PASS'
    print(f"{verdict}  draft was {draft_label}; jury picked {ans.get('pick')} (confidence {conf})")
    for t in ans.get('tells', []):
        print('  tell:', t)
    for s in ans.get('real_signs', []):
        print('  real:', s)
    sys.exit(1 if verdict == 'FAIL' else 0)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    m = sub.add_parser('make')
    m.add_argument('draft')
    m.add_argument('--type', default='landing')
    m.add_argument('--k', type=int, default=3)
    m.add_argument('--seed', type=int, default=None)
    m.add_argument('--like', help='only these pages as the real excerpts, comma-separated slugs (same register as the draft)')
    m.add_argument('--since', help='only real texts dated on or after YYYY-MM-DD (e-mails, WhatsApp, ads: the same period as the draft)')
    m.add_argument('--out', default='jury')
    s = sub.add_parser('score')
    s.add_argument('key')
    s.add_argument('answer')
    a = ap.parse_args()
    make(a) if a.cmd == 'make' else score(a)


if __name__ == '__main__':
    main()
