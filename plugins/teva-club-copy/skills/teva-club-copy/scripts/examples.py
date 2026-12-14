"""The corpus as a catalog: find the real academy pages to read before writing.

  python3 examples.py list [--type landing]            every page of a type, with words and title
  python3 examples.py find <word> [<word> ...] [--type T] [--n 5]
                                                       pages ranked by how often they use the words (topic, product, lecturer)
  python3 examples.py show <slug|url-part> [--section <heading word>]
                                                       print one page, or only the section under a heading that has the word
  python3 examples.py outline [<slug|url-part>] [--type T]
                                                       the skeleton: headings and buttons in order, words in between
  python3 examples.py sections <heading word> [--type T] [--n 6]
                                                       the same section across pages ("למי", "סילבוס", "מחיר", "מרצה", "שאלות")
Never write from memory of the voice: open two or three real pages of the same type first."""
import argparse, json, os, re, sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORPUS = os.path.join(SKILL, 'corpus')


def pages(typ=None):
    idx = json.load(open(os.path.join(CORPUS, 'index.json'), encoding='utf-8'))
    out = [r for r in idx['pages'] if 'file' in r and (not typ or r['type'] == typ)]
    for r in out:
        r['slug'] = r['file'].split('/', 1)[1][:-3]
    return out


def text(r):
    return open(os.path.join(CORPUS, r['file']), encoding='utf-8').read()


def section(t, word):
    """The lines from the first heading containing word up to the next heading of the same or higher level."""
    lines, out, level = t.split('\n'), [], None
    for ln in lines:
        m = re.match(r'(#+)\s', ln)
        if level is None:
            if m and word in ln:
                level = len(m.group(1))
                out.append(ln)
        else:
            if m and len(m.group(1)) <= level:
                break
            out.append(ln)
    return '\n'.join(l for l in out if l.strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['list', 'find', 'show', 'sections', 'outline'])
    ap.add_argument('args', nargs='*')
    ap.add_argument('--type')
    ap.add_argument('--n', type=int, default=5)
    ap.add_argument('--section')
    a = ap.parse_args()

    if a.cmd == 'list':
        for r in sorted(pages(a.type), key=lambda r: (r['type'], -r['words'])):
            print(f"{r['type']:<11} {r['words']:>5}w  {r['slug']:<45} {r['title'][:60]}")
    elif a.cmd == 'find':
        scored = []
        for r in pages(a.type):
            t = text(r)
            s = sum(t.count(w) for w in a.args)
            if s:
                scored.append((s, r))
        for s, r in sorted(scored, key=lambda x: -x[0])[:a.n]:
            print(f"{s:>4} hits  {r['type']:<11} {r['slug']:<45} {r['url']}")
    elif a.cmd == 'show':
        key = a.args[0] if a.args else ''
        hit = [r for r in pages(a.type) if key == r['slug'] or key in r['url'] or key in r['slug']]
        if not hit:
            sys.exit(f'no page matches {key}; try: examples.py list')
        r = hit[0]
        t = text(r)
        print(section(t, a.section) if a.section else t)
    elif a.cmd == 'outline':
        key = a.args[0] if a.args else ''
        for r in sorted(pages(a.type), key=lambda r: r['slug']):
            if key and key not in r['slug'] and key not in r['url']:
                continue
            print(f"\n===== {r['url']}  ({r['words']} words{', author ' + str(r['author']) if r.get('author') else ''})")
            gap = 0
            for ln in text(r).split('\n')[1:]:
                if ln.startswith(('url:', 'title:', 'type:', 'words:', 'author:', 'created:', '---')) or not ln.strip():
                    continue
                if ln.startswith('#') or ln.startswith('[כפתור'):
                    if gap:
                        print(f'    ... {gap} words')
                    print('  ' + ln.replace('**', ''))
                    gap = 0
                else:
                    gap += len(re.findall(r'[\u0590-\u05FF]+', ln))
            if gap:
                print(f'    ... {gap} words')
    elif a.cmd == 'sections':
        word, n = a.args[0], 0
        for r in sorted(pages(a.type), key=lambda r: -r['words']):
            s = section(text(r), word)
            if s:
                print(f"\n===== {r['url']}\n{s}")
                n += 1
                if n >= a.n:
                    break


if __name__ == '__main__':
    main()
