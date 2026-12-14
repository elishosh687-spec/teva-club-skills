"""Is this copy of the skill installed and able to run? A quick check for a new machine or a new install (the client's
copy included). Reads only this folder; changes nothing. Exit 1 if something the skill needs is missing.

  python3 doctor.py"""
import json, os, subprocess, sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = []


def row(name, good, fix=''):
    rows.append((name, good, fix))


def main():
    row('Python 3.9 or newer', sys.version_info >= (3, 9), 'install a newer Python 3')
    sk = os.path.join(SKILL, 'SKILL.md')
    row('SKILL.md', os.path.exists(sk), 'unpack the whole skill folder, not single files')
    for f in ('references/stats.json', 'references/lexicon.json', 'references/catalog.json', 'references/gate_rules.json',
              'corpus/index.json'):
        p = os.path.join(SKILL, f)
        try:
            json.load(open(p, encoding='utf-8'))
            row(f, True)
        except Exception as e:
            row(f, False, f'missing or broken ({type(e).__name__}): reinstall the skill')
    cat = json.load(open(os.path.join(SKILL, 'references', 'catalog.json'), encoding='utf-8'))['types']
    missing = [t['recipe'] for t in cat if not os.path.exists(os.path.join(SKILL, t['recipe']))]
    row(f'recipes for the {len(cat)} catalog types', not missing, f'missing: {missing}')
    for s in ('examples.py', 'check_voice.py', 'jury.py', 'catalog.py', 'textstats.py'):
        row(f'scripts/{s}', os.path.exists(os.path.join(SKILL, 'scripts', s)), 'reinstall the skill')
    probe = os.path.join(SKILL, 'tests', 'bad', 'sms_good.md')
    if os.path.exists(probe):
        r = subprocess.run([sys.executable, os.path.join(SKILL, 'scripts', 'check_voice.py'), probe, '--type', 'sms',
                            '--facts', probe], capture_output=True, text=True)
        row('the gate runs (a known-good SMS passes)', r.returncode == 0, (r.stdout + r.stderr)[-200:])
    extra = os.path.exists(os.path.join(SKILL, 'scripts', 'find_examples.py'))
    print('\n'.join(f"{'OK  ' if g else 'MISS'}  {n}" + ('' if g else f'  ->  {fix}') for n, g, fix in rows))
    print('\nmore real examples (find_examples.py): ' + ('available' if extra else 'not in this copy (fine)'))
    bad = [n for n, g, _ in rows if not g]
    print('\nREADY' if not bad else f'\n{len(bad)} missing')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
