#!/usr/bin/env python3
"""Brand logos next to every tool name: tags in detail windows, case tool lists, the app wall and app pages.

brands.json (built by logos_build.py from the brands' original logos) holds one symbol per tool. Pages use
<svg class="bi"><use href="#bi-…"/></svg>; build_v2.py adds a sprite with only the symbols a page uses.
Original colours are kept; Simple Icons glyphs ("mono") are painted in the brand colour (--c).
"""
import json, re, pathlib

SEC = pathlib.Path(__file__).parent
_D = json.loads((SEC / 'brands.json').read_text(encoding='utf-8'))
BRANDS, ALIAS = _D['brands'], {**_D['alias'], 'Alerty w Telegramie': 'Telegram'}
ICONS = BRANDS                       # names known to the site (kept for older imports)


def _id(name):
    return 'bi-' + re.sub(r'[^a-z0-9]', '', name.lower())


def known(text):
    t = re.sub(r'\s+', ' ', text.replace('&shy;', '')).strip()
    t = ALIAS.get(t, t)
    return t if t in BRANDS else None


def icon(text, cls='bi'):
    name = known(text)
    if not name: return ''
    b = BRANDS[name]
    w = _aspect(name)
    style = []
    if b.get('mono'): style.append(f'--c:{b["c"] or "currentColor"}')
    if w > 1.25: style.append(f'--w:{min(w, 3.2):.2f}')        # wide wordmarks keep their proportions
    st = f' style="{";".join(style)}"' if style else ''
    return f'<svg class="{cls}{" bi-m" if b.get("mono") else ""}{" bi-w" if w > 1.25 else ""}"{st} aria-hidden="true" focusable="false"><use href="#{_id(name)}"/></svg>'


def _aspect(name):
    p = [float(x) for x in BRANDS[name]['vb'].split()]
    return p[2] / p[3] if len(p) == 4 and p[3] else 1


def sprite(doc):
    """Symbols for the logos this page uses (inserted once, before </body>)."""
    ids = set(re.findall(r'href="#(bi-[a-z0-9]+)"', doc))
    if not ids: return doc
    syms = [f'<symbol id="{_id(n)}" viewBox="{b["vb"]}">{b["inner"]}</symbol>' for n, b in BRANDS.items() if _id(n) in ids]
    sp = '<svg class="ap-sprite" aria-hidden="true" focusable="false"><defs>' + ''.join(syms) + '</defs></svg>\n'
    return doc.replace('</body>', sp + '</body>', 1)


def decorate(doc):
    """Put the brand logo in front of every tool name in tag lists."""
    def spans(block, tag):
        return re.sub(rf'<{tag}>([^<]+)</{tag}>', lambda m: f'<{tag} class="bi-t">{icon(m.group(1))}{m.group(1)}</{tag}>' if known(m.group(1)) else m.group(0), block)
    doc = re.sub(r'(<div class="dt-tags">)(.*?)(</div>)', lambda m: m.group(1) + spans(m.group(2), 'span') + m.group(3), doc, flags=re.S)
    doc = re.sub(r'(<ul class="cs-tools">)(.*?)(</ul>)', lambda m: m.group(1) + spans(m.group(2), 'li') + m.group(3), doc, flags=re.S)
    doc = re.sub(r'<span class="ap-pill">([^<]+)</span>', lambda m: f'<span class="ap-pill bi-t">{icon(m.group(1))}{m.group(1)}</span>' if known(m.group(1)) else m.group(0), doc)
    return doc


CSS = '''
/* brand logos next to tool names (sections/brand.py, original colours from brands.json) */
.bi{display:inline-block;flex:none;width:1.15em;height:1.15em;fill:currentColor;color:var(--ink);vertical-align:-.2em;margin-right:.45em;overflow:visible}
.bi.bi-m{fill:var(--c,currentColor)}
.bi.bi-w{width:calc(1.15em * var(--w,1))}
.bi-t{display:inline-flex;align-items:center}
.bi-t .bi{vertical-align:0}
/* dark theme: logos sit on a light plate, like app icons, so dark brand colours stay visible */
[data-theme="dark"] :is(.bi,.int-lg,.ax-lg,.ap-side .ax-brand svg){color:#201e1f}
[data-theme="dark"] .bi{background:#f4f3f1;border-radius:.3em;padding:.12em;box-sizing:content-box}
[data-theme="dark"] .int-tile .int-lg{background:#f4f3f1;border-radius:6px;padding:3px;box-sizing:content-box}
[data-theme="dark"] :is(.ax-logo,.ax-rl,.ax-fi,.ax-ti,.ap-side .ax-brand){background:#f4f3f1}
'''
