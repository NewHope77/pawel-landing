#!/usr/bin/env python3
"""Three languages from one Polish page.

The Polish page built by build_v2.py is the source. Every piece of visible text
(a run of text with its inline tags), every translatable attribute and the
JSON-LD strings become "units". redesign/i18n/<lang>.json maps the Polish unit
to its translation. The build stops if a unit has no translation or if a
translation changes the tags inside a unit.

  python3 i18n.py extract     -> redesign/i18n/units.json (what needs a translation)
  python3 i18n.py missing     -> units that en.json / ua.json still lack
"""
import re, json, html, pathlib, sys, os

HERE = pathlib.Path(__file__).parent
DIR = HERE / 'i18n'
SITE = 'https://pawelsweb.pl'

LANGS = {            # code: (url path, html lang, og:locale, name, short); Paul 08.12.2026: Polish is the default, at the root
    'pl': ('/',    'pl', 'pl_PL', 'Polski',     'PL'),
    'en': ('/en/', 'en', 'en_GB', 'English',    'EN'),
    'ua': ('/ua/', 'uk', 'uk_UA', 'Українська', 'UA'),
}
ORDER = ['pl', 'en', 'ua']

INLINE = {'a', 'b', 'strong', 'em', 'i', 'br', 'small', 'code', 'u', 's', 'sup', 'sub', 'abbr', 'time', 'q'}
VOID = {'br', 'img', 'input', 'meta', 'link', 'hr', 'source', 'wbr'}
RAW = ('script', 'style', 'svg')
ATTRS = ('alt', 'title', 'aria-label', 'placeholder', 'data-lb-cap')
META = re.compile(r'(?:name|property)="(?:description|og:title|og:description|og:image:alt|og:site_name|twitter:title|twitter:description)"')
LETTER = re.compile(r'[^\W\d_]')
LD_KEYS = {'name', 'description', 'jobTitle', 'text', 'knowsAbout'}
KEEP = {'Paweł Stelmakh', 'Paweł&nbsp;', 'Stelmakh', 'PS'}          # never translated

norm = lambda s: re.sub(r'\s+', ' ', s).strip()
TOK = re.compile(r'<!--.*?-->|<(/?)([a-zA-Z][a-zA-Z0-9-]*)\b[^>]*>', re.S)


def _tokens(doc):
    """Yield (kind, start, end, name) for text / tag tokens, skipping script/style/svg bodies."""
    pos, low = 0, doc.lower()
    while pos < len(doc):
        m = TOK.search(doc, pos)
        if not m:
            yield ('text', pos, len(doc), ''); return
        if m.start() > pos:
            yield ('text', pos, m.start(), '')
        name = (m.group(2) or '').lower()
        if m.group(0).startswith('<!--'):
            yield ('block', m.start(), m.end(), '!')
            pos = m.end(); continue
        if not m.group(1) and name in RAW:
            close = low.find(f'</{name}>', m.end())
            if name == 'script' and 'application/ld+json' in m.group(0):
                yield ('ld', m.end(), close, 'script')
            yield ('block', m.start(), close + len(name) + 3, name)
            pos = close + len(name) + 3; continue
        kind = ('close' if m.group(1) else 'open') if name in INLINE else 'block'
        yield (kind, m.start(), m.end(), name)
        pos = m.end()


def _trim(run, doc):
    """Cut a run of tokens down to the part that carries text, with balanced edge tags."""
    while True:
        before = len(run)
        while run and run[0][0] == 'text' and not doc[run[0][1]:run[0][2]].strip(): run.pop(0)
        while run and run[-1][0] == 'text' and not doc[run[-1][1]:run[-1][2]].strip(): run.pop()
        while run and (run[0][0] == 'close' or run[0][3] == 'br'): run.pop(0)
        while run and (run[-1][0] == 'open'): run.pop()
        # an opening tag at the start whose closing tag is outside the run, and the reverse at the end
        if run and run[0][0] == 'open' and not _closes_inside(run, 0): run.pop(0)
        if run and run[-1][0] == 'close' and not _opens_inside(run, len(run) - 1): run.pop()
        if len(run) == before: return run


def _closes_inside(run, i):
    depth, name = 0, run[i][3]
    for t in run[i:]:
        if t[3] == name and t[0] == 'open': depth += 1
        if t[3] == name and t[0] == 'close':
            depth -= 1
            if depth == 0: return True
    return False


def _opens_inside(run, i):
    depth, name = 0, run[i][3]
    for t in reversed(run[:i + 1]):
        if t[3] == name and t[0] == 'close': depth += 1
        if t[3] == name and t[0] == 'open':
            depth -= 1
            if depth == 0: return True
    return False


def units(doc):
    """List of (start, end, kind, polish_key) for everything that needs a translation."""
    out, run = [], []

    def flush():
        r = _trim(run[:], doc)
        if r:
            a, b = r[0][1], r[-1][2]
            seg = doc[a:b]
            lead = len(seg) - len(seg.lstrip()); trail = len(seg) - len(seg.rstrip())
            a, b = a + lead, b - trail
            text = re.sub(r'<[^>]+>', '', doc[a:b])
            if LETTER.search(html.unescape(text)):
                out.append((a, b, 'html', norm(doc[a:b])))
        run.clear()

    for kind, a, b, name in _tokens(doc):
        if kind in ('text', 'open', 'close'):
            run.append((kind, a, b, name))
        else:
            flush()
        if kind in ('open', 'block') and name not in ('!',):
            tag = doc[a:b]
            if name == 'meta' and not META.search(tag):
                continue
            for at in ATTRS + (('content',) if name == 'meta' else ()) + ('data-tasks',):
                for m in re.finditer(r'\s' + at + r'="([^"]*)"', tag):
                    va, vb = a + m.start(1), a + m.end(1)
                    val = html.unescape(m.group(1))
                    if at == 'data-tasks':
                        for part in val.split(';'):
                            task = part.split('|', 1)[1]
                            out.append((va, vb, 'task', norm(task)))
                    elif LETTER.search(val):
                        out.append((va, vb, 'attr', norm(val)))
        if kind == 'ld':
            for s in _ld_strings(json.loads(doc[a:b])):
                out.append((a, b, 'ld', s))
    flush()
    return out


def _ld_strings(o, key=None):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in LD_KEYS or isinstance(v, (dict, list)):
                yield from _ld_strings(v, k)
    elif isinstance(o, list):
        for v in o: yield from _ld_strings(v, key)
    elif isinstance(o, str) and key in LD_KEYS and LETTER.search(o):
        yield norm(o)


def _ld_apply(o, t, key=None):
    if isinstance(o, dict):
        return {k: (_ld_apply(v, t, k) if (k in LD_KEYS or isinstance(v, (dict, list))) else v) for k, v in o.items()}
    if isinstance(o, list):
        return [_ld_apply(v, t, key) for v in o]
    if isinstance(o, str) and key in LD_KEYS and LETTER.search(o):
        return t(norm(o))
    return o


tags_of = lambda s: re.findall(r'<[^>]+>', s)


def translate(doc, lang):
    """Replace every unit of the Polish page with its translation."""
    if lang == 'pl':
        return doc
    table = json.loads((DIR / f'{lang}.json').read_text(encoding='utf-8'))
    missing, bad = [], []

    def t(key):
        if key in KEEP: return key
        v = table.get(key)
        if v is None: missing.append(key); return key
        return v

    edits = {}
    for a, b, kind, key in units(doc):
        if kind == 'html':
            v = t(key)
            if v is not key and [x for x in tags_of(v)] != tags_of(key) and key not in TAG_FREE:
                bad.append((key, v))
            edits[(a, b)] = v
        elif kind == 'attr':
            edits[(a, b)] = html.escape(t(key), quote=True)
        elif kind == 'task':
            raw = html.unescape(doc[a:b])
            parts = [p.split('|', 1) for p in raw.split(';')]
            edits[(a, b)] = html.escape(';'.join(p + '|' + t(norm(x)) for p, x in parts), quote=True)
        elif kind == 'ld':
            if (a, b) not in edits:
                data = _ld_apply(json.loads(doc[a:b]), t)
                for g in data.get('@graph', []):
                    if 'inLanguage' in g: g['inLanguage'] = LANGS[lang][1]
                    if 'priceRange' in g: g['priceRange'] = g['priceRange'].replace('zł', 'PLN')
                edits[(a, b)] = '\n' + json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    if missing and os.environ.get('I18N_DRAFT'):
        print(f'  DRAFT {lang}: {len(missing)} units shown in Polish (no translation yet)')
    elif missing:
        raise SystemExit(f'{lang}: {len(missing)} units without translation, first: {missing[:5]}')
    if bad:
        raise SystemExit(f'{lang}: tags changed in {len(bad)} units, first: {bad[:3]}')
    spans = sorted(edits)
    for (a1, b1), (a2, b2) in zip(spans, spans[1:]):
        assert b1 <= a2, ('overlapping units', doc[a1:b1][:80], doc[a2:b2][:80])
    parts, pos = [], 0
    for (a, b), v in sorted(edits.items()):
        parts.append(doc[pos:a]); parts.append(v); pos = b
    parts.append(doc[pos:])
    return ''.join(parts)


TAG_FREE = set()   # units where the translation may use a different tag layout


JS = {
    'en': {"'Gotowe ✓'": "'Done ✓'", "'W toku'": "'In progress'"},
    'ua': {"'Gotowe ✓'": "'Готово ✓'", "'W toku'": "'В роботі'"},
}


def switcher(lang, page=''):
    """Language button + menu in the header, and the language links in the footer."""
    cur = LANGS[lang]
    links = ''.join(
        f'<a class="lang-o{" on" if c == lang else ""}" href="{LANGS[c][0]}{page}" hreflang="{LANGS[c][1]}" lang="{LANGS[c][1]}"'
        f'{" aria-current=\"page\"" if c == lang else ""}><b>{LANGS[c][4]}</b><span>{LANGS[c][3]}</span></a>' for c in ORDER)
    label = {'en': 'Language', 'pl': 'Język', 'ua': 'Мова'}[lang]
    nav = (f'<div class="lang"><button class="lang-btn" id="langBtn" type="button" aria-label="{label}: {cur[3]}" aria-expanded="false" aria-controls="langPop">{cur[4]}</button>'
           f'<div class="lang-pop" id="langPop" aria-label="{label}" hidden>{links}</div></div>')
    foot = '<span class="foot-lang">' + ''.join(
        f'<a href="{LANGS[c][0]}{page}" hreflang="{LANGS[c][1]}" lang="{LANGS[c][1]}"{" aria-current=\"page\"" if c == lang else ""}>{LANGS[c][4]}</a>' for c in ORDER) + '</span>'
    return nav, foot


def strip_blog(doc):
    """The blog is written in Polish: only the Polish page shows and links to it."""
    doc = re.sub(r'\n<section[^>]*id="blog".*?</section>\n', '\n', doc, count=1, flags=re.S)
    doc = re.sub(r'<li><a href="blog/">[^<]*</a></li>', '', doc)
    doc = re.sub(r'<a href="blog/">[^<]*</a>', '', doc)
    assert 'blog/' not in re.sub(r'<script type="application/ld\+json">.*?</script>', '', doc, flags=re.S), re.findall(r'.{60}blog/.{30}', doc)[:3]
    return doc


def _abs(v):
    return v if re.match(r'^(?:[a-z]+:|/|#|\.\./)', v) or not v else '/' + v


def localize(doc, lang, page=''):
    """The Polish page -> the page for one language, with its own URLs, hreflang and switcher."""
    path, hl, loc = LANGS[lang][:3]
    out = translate(doc if lang == 'pl' else strip_blog(doc), lang)
    for o, n in JS.get(lang, {}).items():
        assert o in out, o
        out = out.replace(o, n)
    nav, foot = switcher(lang, page)
    assert out.count('<!--LANG-NAV-->') == 1 and out.count('<!--LANG-FOOT-->') == 1
    out = out.replace('<!--LANG-NAV-->', nav).replace('<!--LANG-FOOT-->', foot)
    out = out.replace('<html lang="pl"', f'<html lang="{hl}"', 1)
    # the portfolio page lives under each language; links to sections of the home page go there
    out = re.sub(r'href="(web|pricing|privacy|integrations(?:/[a-z0-9-]+)?|home)/(#[^"]*)?"',
                 lambda m: f'href="{path}{"" if m.group(1) == "home" else m.group(1) + "/"}{m.group(2) or ""}"', out)
    if page:
        ids = set(re.findall(r'\sid="([^"]+)"', out))
        out = re.sub(r'href="#([^"]+)"', lambda m: m.group(0) if m.group(1) in ids else f'href="{path}#{m.group(1)}"', out)
    # root-relative assets, so /en/ and /ua/ find the same files
    out = re.sub(r'(\s(?:src|href|data-lb)=")([^"]*)"', lambda m: m.group(1) + _abs(m.group(2)) + '"', out)
    out = re.sub(r'(\ssrcset=")([^"]*)"', lambda m: m.group(1) + ', '.join(
        _abs(c.strip().split(' ')[0]) + ' ' + ' '.join(c.strip().split(' ')[1:]) for c in m.group(2).split(',')) + '"', out)
    out = re.sub(r"(\sdata-gallery=')([^']*)'", lambda m: m.group(1) + json.dumps([_abs(x) for x in json.loads(m.group(2))]) + "'", out)
    if lang != 'pl':
        assert '/blog/' not in out, re.findall(r'.{80}/blog/.{40}', out)[:3]
    # canonical, og:url, og:locale, hreflang
    url = SITE + path + page
    out = out.replace(f'<link rel="canonical" href="{SITE}/">', f'<link rel="canonical" href="{url}">\n' + '\n'.join(
        f'<link rel="alternate" hreflang="{LANGS[c][1]}" href="{SITE}{LANGS[c][0]}{page}">' for c in ORDER)
        + f'\n<link rel="alternate" hreflang="x-default" href="{SITE}/{page}">', 1)
    out = out.replace(f'<meta property="og:url" content="{SITE}/">', f'<meta property="og:url" content="{url}">', 1)
    out = out.replace('<meta property="og:locale" content="pl_PL">', f'<meta property="og:locale" content="{loc}">' + ''.join(
        f'\n<meta property="og:locale:alternate" content="{LANGS[c][2]}">' for c in ORDER if c != lang), 1)
    assert f'hreflang="x-default"' in out and f'content="{url}"' in out
    return out


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'extract'
    docs = [strip_blog(f.read_text(encoding='utf-8')) for f in sorted((HERE / '_src').glob('*.html'), key=lambda f: (f.name != 'home.html', f.name))]
    seen, rows = set(), []
    for doc in docs:
     for a, b, kind, key in units(doc):
        if key in seen or key in KEEP: continue
        seen.add(key)
        sec = re.findall(r'<(?:section|header|footer|head)\b[^>]*?(?:id|class)="([^"]+)"', doc[:a])
        rows.append({'pl': key, 'kind': kind, 'where': (sec[-1] if sec else 'head')})
    DIR.mkdir(exist_ok=True)
    if cmd == 'extract':
        (DIR / 'units.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding='utf-8')
        print(len(rows), 'units,', sum(len(r['pl']) for r in rows), 'chars')
    elif cmd == 'check':                      # python3 i18n.py check en
        lang = sys.argv[2]
        have = json.loads((DIR / f'{lang}.json').read_text(encoding='utf-8'))
        keys = {r['pl']: r for r in rows}
        miss = [k for k in keys if k not in have]
        extra = [k for k in have if k not in keys]
        tags = [(k, have[k]) for k, r in keys.items() if k in have and r['kind'] == 'html' and tags_of(have[k]) != tags_of(k)]
        markup = [k for k, r in keys.items() if k in have and r['kind'] != 'html' and re.search(r'<[a-z/][^>]*>|&[a-z#0-9]+;', have[k])]
        names = ('Baśniowa', 'Złota Rączka', 'Złoty Automat', 'NADZÓR360', 'Paweł', 'Bielsko', 'Zegrz', 'Zespół</em>')
        polish = [(k, have[k]) for k in keys if k in have and re.search('[ąćęłńśźżĄĆĘŁŃŚŹŻ]', re.sub('|'.join(names), '', have[k]))]
        print(f'{lang}: {len(have)}/{len(keys)} units, missing {len(miss)}, extra {len(extra)}, tag mismatch {len(tags)}, markup in plain text {len(markup)}, polish letters {len(polish)}')
        for x in miss[:15]: print('  MISSING', x[:120])
        for x in extra[:15]: print('  EXTRA', x[:120])
        for k, v in tags[:15]: print('  TAGS', k[:100], '=>', v[:100])
        for x in markup[:15]: print('  MARKUP', x[:120])
        for k, v in polish[:15]: print('  POLISH?', v[:120])
    elif cmd == 'checkpart':                  # python3 i18n.py checkpart parts/todo-A.json parts/en-A.json
        todo = json.loads((DIR / sys.argv[2]).read_text(encoding='utf-8')); part = json.loads((DIR / sys.argv[3]).read_text(encoding='utf-8'))
        miss = [r['pl'] for r in todo if r['pl'] not in part]
        tags = [(r['pl'], part[r['pl']]) for r in todo if r['pl'] in part and r['kind'] == 'html' and tags_of(part[r['pl']]) != tags_of(r['pl'])]
        markup = [r['pl'] for r in todo if r['pl'] in part and r['kind'] != 'html' and re.search(r'<[a-z/][^>]*>|&[a-z#0-9]+;', part[r['pl']])]
        print(f'{sys.argv[3]}: {len(part)}/{len(todo)}, missing {len(miss)}, tag mismatch {len(tags)}, markup in plain text {len(markup)}')
        for x in miss[:10]: print('  MISSING', x[:100])
        for k, v in tags[:10]: print('  TAGS', k[:90], '=>', v[:90])
        for x in markup[:10]: print('  MARKUP', x[:100])
    elif cmd == 'missing':
        for lang in ('en', 'ua'):
            f = DIR / f'{lang}.json'
            have = json.loads(f.read_text(encoding='utf-8')) if f.exists() else {}
            miss = [r['pl'] for r in rows if r['pl'] not in have]
            print(lang, len(miss), 'missing', miss[:8])
