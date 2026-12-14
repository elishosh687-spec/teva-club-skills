"""The numbered catalog of Teva Club text types (references/catalog.json), the first thing shown in STEP 0.

  python3 catalog.py list            the 16 types: number, name, channel, the gate's --type
  python3 catalog.py show 03         one type: when, when not, the knobs, its recipe, how to find more real examples
  python3 catalog.py show reminder_live
  python3 catalog.py recipe 03       the whole recipe file

The numbers are stable: a new type is added at the end, never renumbered."""
import json, os, sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = json.load(open(os.path.join(SKILL, 'references', 'catalog.json'), encoding='utf-8'))
HAS_FIND = os.path.exists(os.path.join(SKILL, 'scripts', 'find_examples.py'))


def pick(key):
    key = key.lstrip('#').zfill(2) if key.isdigit() else key
    for t in CAT['types']:
        if key in (t['n'], t['id']):
            return t
    sys.exit(f'No type "{key}". python3 catalog.py list')


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'list'
    if cmd == 'list':
        print(CAT['about'] + '\n')
        for t in CAT['types']:
            print(f"{t['n']}  {t['name_he']:<38} {t['channel']:<9} --type {t['gate']}")
        print('\nלפרטים: python3 scripts/catalog.py show <מספר>')
    elif cmd in ('show', 'recipe') and len(sys.argv) > 2:
        t = pick(sys.argv[2])
        if cmd == 'recipe':
            print(open(os.path.join(SKILL, t['recipe']), encoding='utf-8').read())
            return
        print(f"{t['n']} · {t['name_he']} ({t['id']})")
        print(f"מתי: {t['when']}")
        if t.get('not_when'):
            print(f"לא מתי: {t['not_when']}")
        print(f"הבדיקה: check_voice.py --type {t['gate']}")
        print('כפתורים: ' + ' | '.join(t['knobs']))
        print(f"המתכון: {t['recipe']}")
        if t.get('stats'):
            print(f"מהארכיון: {t['stats']}")
        if HAS_FIND and t.get('find'):
            print(f"עוד דוגמאות אמיתיות: python3 scripts/find_examples.py {t['find']}")
    else:
        print(__doc__)


if __name__ == '__main__':
    main()
