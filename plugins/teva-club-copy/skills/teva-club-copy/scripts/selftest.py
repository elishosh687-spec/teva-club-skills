"""The gate's own test: does check_voice.py still tell good from bad? Run after any change to the gate, the rules
(references/gate_rules.json), the catalog or the recipes. Exit 1 on any failure.

  1. every generic AI sample in tests/generic/ FAILs
  2. every fixture in tests/bad/ gets the verdict and the rules its first line expects
     (<!-- expect: <type> <PASS|FAIL> <rule> ... -->), and prints a fix line for each of them
  3. every worked example in examples/ PASSes
  4. the catalog: every type has its recipe, a known --type, at least one real «quote», and the recipe stays short
  5. only where the archive of sent messages is on this machine (scripts/find_examples.py finds it): the strongest sent
     e-mails since 2023 mostly PASS (at least 8 of 10) and every e-mail with a banned claim FAILs ("15,000" aside: allowed when the facts say it)

  python3 selftest.py            all of it
  python3 selftest.py --quick    1-4 only"""
import glob, json, os, re, subprocess, sys, tempfile

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GATE = os.path.join(SKILL, 'scripts', 'check_voice.py')
TYPES = {'landing', 'webinar', 'club', 'category', 'lms_course', 'home', 'email', 'email_auto', 'whatsapp', 'ad', 'sms'}
RECIPE_MAX_LINES = 90
results = []


def ok(name, cond, detail=''):
    results.append((name, bool(cond), detail))


def gate(path, typ, *flags):
    r = subprocess.run([sys.executable, GATE, path, '--type', typ, '--json', '--facts', path, *flags],
                       capture_output=True, text=True)
    try:
        return json.loads(r.stdout)
    except json.JSONDecodeError:
        return {'verdict': 'ERROR', 'fails': [r.stderr[-300:]], 'warns': [], 'fixes': {}}


def rules_hit(out):
    """The rule ids behind the messages, read back from the fix lines (each rule has its own fix)."""
    rules = json.load(open(os.path.join(SKILL, 'references', 'gate_rules.json'), encoding='utf-8'))['fixes']
    by_fix = {v['fix']: k for k, v in rules.items()}
    return {by_fix.get(f['fix']) for f in out.get('fixes', {}).values()}


def main():
    quick = '--quick' in sys.argv
    gen = sorted(glob.glob(os.path.join(SKILL, 'tests', 'generic', '*.md')))
    res = {os.path.basename(g): gate(g, 'email' if 'email' in g else 'landing', '--voice-only')['verdict'] for g in gen}
    ok('generic samples FAIL', gen and all(v == 'FAIL' for v in res.values()), str(res))

    bad = sorted(glob.glob(os.path.join(SKILL, 'tests', 'bad', '*.md')))
    wrong = []
    for b in bad:
        m = re.match(r'<!-- expect: (\S+) (PASS|FAIL)((?: \S+)*) -->', open(b, encoding='utf-8').readline())
        if not m:
            wrong.append(f'{os.path.basename(b)}: no expect line'); continue
        typ, verdict, want = m.group(1), m.group(2), set(m.group(3).split())
        out = gate(b, typ)
        got = rules_hit(out)
        if out['verdict'] != verdict or not want <= got:
            wrong.append(f"{os.path.basename(b)}: {out['verdict']} (want {verdict}), rules {sorted(r for r in got if r)} (want {sorted(want)})")
    ok('fixtures: each gets its verdict, its rules and a fix line', bad and not wrong, f'{len(bad)} fixtures; ' + '; '.join(wrong))

    ex = sorted(glob.glob(os.path.join(SKILL, 'examples', '*', 'draft.md')))
    ex_res = {}
    for d in ex:
        meta = json.load(open(os.path.join(os.path.dirname(d), 'meta.json'), encoding='utf-8'))
        facts = [os.path.join(os.path.dirname(d), f) for f in meta.get('facts', ['facts.md'])]
        r = subprocess.run([sys.executable, GATE, d, '--type', meta.get('type', 'landing'), '--json', '--facts', *facts],
                           capture_output=True, text=True)
        ex_res[os.path.basename(os.path.dirname(d))] = json.loads(r.stdout)['verdict']
    ok('worked examples PASS', ex and all(v == 'PASS' for v in ex_res.values()), str(ex_res))

    cat = json.load(open(os.path.join(SKILL, 'references', 'catalog.json'), encoding='utf-8'))['types']
    probs = []
    for i, t in enumerate(cat, 1):
        if t['n'] != f'{i:02d}':
            probs.append(f"{t['id']}: number {t['n']}, expected {i:02d}")
        p = os.path.join(SKILL, t['recipe'])
        if not os.path.exists(p):
            probs.append(f"{t['id']}: no {t['recipe']}"); continue
        rec = open(p, encoding='utf-8').read()
        if not set(re.split(r'\s*/\s*', t['gate'])) <= TYPES:
            probs.append(f"{t['id']}: unknown --type {t['gate']}")
        if '«' not in rec:
            probs.append(f"{t['id']}: no real «quote» in the recipe")
        if rec.count('\n') > RECIPE_MAX_LINES:
            probs.append(f"{t['id']}: recipe {rec.count(chr(10))} lines (max {RECIPE_MAX_LINES})")
    ok(f'catalog: {len(cat)} types, each with a short recipe, a known --type and real quotes', not probs, '; '.join(probs))

    if not quick:
        sys.path.insert(0, os.path.join(SKILL, 'scripts'))
        data = None
        if os.path.exists(os.path.join(SKILL, 'scripts', 'find_examples.py')):
            import find_examples
            p = os.path.join(find_examples.DATA, 'messages.jsonl')
            if os.path.exists(p):
                data = [json.loads(l) for l in open(p, encoding='utf-8')]
        if data is None:
            ok('archive: not on this machine, skipped', True, '')
        else:
            em = [m for m in data if m['kind'] == 'email' and m['words'] >= 30]
            top = sorted((m for m in em if m.get('click_rel') and m['date'] >= '2023' and not m['banned']),
                         key=lambda m: -m['click_rel'])[:10]
            # "15,000" is allowed when the facts say it, and the facts here are the text itself: not a test of the gate
            banned = [m for m in em if set(m['banned']) - {'15,000'}]
            tmp = tempfile.mkdtemp()

            def run(m):
                f = os.path.join(tmp, 'm.md')
                open(f, 'w', encoding='utf-8').write(f"subject: {m['subject']}\n\n{m['body']}")
                return gate(f, 'email')['verdict']
            top_pass = sum(run(m) == 'PASS' for m in top)
            ok('archive: the 10 strongest e-mails since 2023 mostly PASS (8+)', top_pass >= 8, f'{top_pass}/10 pass')
            ban_fail = sum(run(m) == 'FAIL' for m in banned)
            ok('archive: every e-mail with a banned claim FAILs', ban_fail == len(banned), f'{ban_fail}/{len(banned)} fail')

    width = max(len(n) for n, _, _ in results)
    for n, good, d in results:
        print(f"{'PASS' if good else 'FAIL'}  {n:<{width}}  {d}")
    bad_n = [n for n, good, _ in results if not good]
    print('\nALL PASS' if not bad_n else f'\n{len(bad_n)} FAILED')
    sys.exit(1 if bad_n else 0)


if __name__ == '__main__':
    main()
