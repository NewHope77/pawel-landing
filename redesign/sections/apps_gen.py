#!/usr/bin/env python3
"""One page per integrated app: integrations/<slug>/ (built by build_v2.py through pages()).

Data: integracje_gen.APPS (what / benefits / how / flow / related) + integracje_pages.json
(lead, 6 use cases, 4 FAQ, texts for the animated hero scene). All text stays in the HTML so
i18n.py can translate it. Scenes use the shared ap-* mock-UI kit (zespol.css / zespol.js).
"""
import json, re, html, pathlib
import integracje_gen as IG
import brand

SEC = pathlib.Path(__file__).parent
WA = 'https://wa.me/48500864204'
e = lambda s: html.escape(str(s), quote=False)
a_ = lambda s: html.escape(str(s), quote=True)
NAME = {a[0]: a[2].replace('&shy;', '') for a in IG.APPS}
ICONNAME = {a[0]: a[1] for a in IG.APPS}
SCENE = {**{s: 'chat' for s in ('telegram', 'whatsapp', 'instagram', 'messenger', 'slack')},
         **{s: 'mail' for s in ('gmail', 'outlook')},
         **{s: 'grid' for s in ('sheets', 'airtable', 'supabase', 'drive', 'stripe', 'p24', 'payu', 'blik', 'woo', 'shopify', 'wordpress', 'cloudflare')},
         **{s: 'cal' for s in ('calendar', 'calendly')},
         **{s: 'kanban' for s in ('hubspot', 'pipedrive', 'notion')},
         **{s: 'flow' for s in ('make', 'n8n', 'zapier')},
         **{s: 'ai' for s in ('openai', 'claude')},
         'elevenlabs': 'voice'}
VIEW = {'chat': 'Rozmowy', 'mail': 'Poczta', 'grid': 'Dane', 'cal': 'Kalendarz', 'kanban': 'Tablica', 'flow': 'Scenariusze', 'ai': 'Asystent', 'voice': 'Projekty'}
SIDE = {'chat': ('chat', 'users', 'bell'), 'mail': ('mail', 'users', 'gear'), 'grid': ('grid', 'chart', 'gear'), 'cal': ('doc', 'users', 'bell'),
        'kanban': ('users', 'chart', 'gear'), 'flow': ('flow', 'bolt', 'gear'), 'ai': ('chat', 'doc', 'gear'), 'voice': ('play', 'doc', 'gear')}
USE_IC = ['bolt', 'chat', 'bell', 'doc', 'users', 'chart']
CUR = '<svg class="ap-cur ax-cur" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3l14 8-6.2 1.6L10 19z"/></svg>'


def bi(slug, cls='bi'):
    return brand.icon(ICONNAME[slug], cls)


def ap_i(n):
    return f'<svg><use href="#ap-i-{n}"/></svg>'


def window(slug, kind, crumb, main, t, hold=3400, top_extra=''):
    side = ''.join(ap_i(n) for n in SIDE[kind])
    return (f'<div class="ap ap-sc ax-sc ax-k-{kind}" data-t="{t}" data-hold="{hold}">'
            f'<div class="ap-side"><span class="ax-brand">{bi(slug, "ax-bl")}</span>{side}</div>'
            f'<div class="ap-top"><span class="ap-crumb">{e(NAME[slug])} <i>/</i> <b>{e(crumb)}</b></span>{top_extra}</div>'
            f'<div class="ap-main">{main}</div></div>')


def toast(text, app, step):
    ic = f'<span class="ax-ti">{bi(app)}</span>' if app else '<span class="ap-tick">✓</span>'
    return f'<div class="ap-toast" data-s="{step}">{ic}<span>{e(text)}</span></div>'


def initials(name):
    p = [x for x in re.split(r'\s+', name.strip()) if x and x[0].isalpha()]
    return ((p[0][0] + (p[1][0] if len(p) > 1 else '')) if p else '•').upper()


# ---------------- scenes ----------------
def s_chat(slug, d):
    msgs = d['msgs']
    out = []
    for i, m in enumerate(msgs, 1):
        cls = 'in' if m['in'] else 'out'
        out.append(f'<div class="ap-msg {cls}" data-s="{i}">{e(m["t"])}</div>')
    btns = ''
    if d.get('btns'):
        n = len(msgs)
        btns = '<div class="ax-btns" data-s="%d">' % n + ''.join(f'<span class="ax-btn">{e(b)}{CUR if i == 0 else ""}</span>' for i, b in enumerate(d['btns'])) + '</div>'
    k = len(msgs)
    steps = [500 + 1000 * i for i in range(k)] + [500 + 1000 * k + 400, 500 + 1000 * k + 1400]
    main = f'<div class="ax-thread">{"".join(out)}{btns}</div>{toast(d["toast"], d.get("toast_app"), k + 2)}'
    pill = f'<span class="ap-pill"><i class="live-dot"></i>{e(d["sub"])}</span>'
    return window(slug, 'chat', d['title'], main, ' '.join(map(str, steps)), top_extra=pill), k + 1


def s_mail(slug, d):
    rows = ''.join(f'<div class="ax-mr"><span class="ap-av">{e(initials(r["f"]))}</span><span class="ax-mt"><b>{e(r["f"])}</b><span>{e(r["s"])}</span></span><time>{e(r["d"])}</time></div>' for r in d['rows'])
    n = d['new']
    new = (f'<div class="ax-mr ax-new" data-s="1"><span class="ap-av">{e(initials(n["f"]))}</span><span class="ax-mt"><b>{e(n["f"])}</b><span>{e(n["s"])}</span><small>{e(n["p"])}</small></span>'
           f'<span class="ax-ms"><time>{e(n["d"])}</time><span class="ap-pill go" data-s="2">{e(d["label"])}</span></span></div>')
    draft = f'<div class="ax-draft" data-s="3"><span class="ap-k">Szkic odpowiedzi · AI</span><p>{e(d["draft"])}</p><span class="ax-btn ax-pri">Wyślij</span></div>'
    main = f'<div class="ap-h"><span>{e(d["box"])}</span><span class="ap-pill">AI</span></div><div class="ax-mail">{new}{rows}</div>{draft}{toast(d["toast"], d.get("toast_app"), 4)}'
    return window(slug, 'mail', d['box'], main, '700 1700 2800 4000'), 0


def s_grid(slug, d):
    cols = d['cols']
    head = '<div class="ap-tr ap-th">' + ''.join(f'<span>{e(c)}</span>' for c in cols) + '</div>'
    def tr(cells, cls='', attr=''):
        cs = ''.join(f'<span>{e(c)}</span>' for c in cells[:3])
        ok = ' ok' if cells[3] == d['st1'] else ''
        return f'<div class="ap-tr{cls}"{attr}>{cs}<span class="ap-pill{ok}">{e(cells[3])}</span></div>'
    rows = ''.join(tr(r) for r in d['rows'])
    nw = d['new']
    new = (f'<div class="ap-tr ax-new" data-s="1">' + ''.join(f'<span>{e(c)}</span>' for c in nw[:3]) +
           f'<span class="ap-sw r"><span class="ap-pill wait" data-e="2">{e(d["st0"])}</span><span class="ap-pill ok" data-s="2">{e(d["st1"])}</span></span></div>')
    main = (f'<div class="ap-h"><span>{e(d["name"])}</span><span class="ap-pill"><i class="live-dot"></i>Na żywo</span></div>'
            f'<div class="ap-tbl ax-tbl">{head}{new}{rows}</div>{toast(d["toast"], d.get("toast_app"), 3)}')
    return window(slug, 'grid', d['name'], main, '700 2100 3300'), 0


def s_cal(slug, d):
    days = d['days']
    def ev(x, cls='', attr=''):
        h = int(x['h'][:2]); row = max(0, min(8, h - 8)) + 1
        return f'<span class="ax-ev{cls}" style="grid-column:{int(x["d"]) + 1};grid-row:{row}/span 2"{attr}><b>{e(x["h"])}</b>{e(x["t"])}</span>'
    head = '<span></span>' + ''.join(f'<span>{e(x)}</span>' for x in days)
    hours = ''.join(f'<span>{h:02d}:00</span>' for h in range(8, 18, 2))
    evs = ''.join(ev(x) for x in d['events']) + ev(d['new'], ' ax-new', ' data-s="1"')
    main = (f'<div class="ap-h"><span>{e(VIEW["cal"])}</span><span class="ap-pill">{e(days[0])} – {e(days[-1])}</span></div>'
            f'<div class="ax-cal"><div class="ax-cd">{head}</div><div class="ax-cb"><div class="ax-ch">{hours}</div><div class="ax-cg">{evs}</div></div></div>'
            f'{toast(d["toast"], d.get("toast_app"), 2)}')
    return window(slug, 'cal', VIEW['cal'], main, '800 2200'), 0


def s_kanban(slug, d):
    st, cards, mv = d['stages'], d['cards'], d['move']
    to = cards[mv]['s'] + 1
    cols = []
    for si, name in enumerate(st):
        items = []
        for ci, c in enumerate(cards):
            if c['s'] != si: continue
            attr = ' data-e="2"' if ci == mv else ''
            cls = ' ax-lift' if ci == mv else ''
            items.append(f'<span class="ax-kc{cls}"{attr}><b>{e(c["t"])}</b><small>{e(c["v"])}</small>{CUR if ci == mv else ""}</span>')
        if si == to:
            c = cards[mv]
            items.insert(0, f'<span class="ax-kc ax-new" data-s="2"><b>{e(c["t"])}</b><small>{e(c["v"])}</small></span>')
        n = sum(1 for c in cards if c['s'] == si) - (si == cards[mv]['s']) + (si == to)
        cols.append(f'<div class="ax-kcol"><span class="ax-kh">{e(name)} <i>{n}</i></span>{"".join(items)}</div>')
    main = f'<div class="ap-h"><span>{e(d["name"])}</span><span class="ap-pill">{len(cards)}</span></div><div class="ax-kb">{"".join(cols)}</div>{toast(d["toast"], d.get("toast_app"), 3)}'
    return window(slug, 'kanban', d['name'], main, '900 2100 3200'), 0


def s_flow(slug, d):
    nodes = ''.join(f'<span class="ax-fn" style="--i:{i}"><span class="ax-fi">{bi(n["app"])}<span class="ax-fok" data-s="{i + 1}">✓</span></span><small>{e(n["t"])}</small></span>' for i, n in enumerate(d['nodes']))
    log = ''.join(f'<li data-s="{i + 2}"><span class="ap-tick">✓</span>{e(x)}</li>' for i, x in enumerate(d['log']))
    main = (f'<div class="ap-h"><span>{e(d["name"])}</span><span class="ap-pill ok">Aktywny</span></div>'
            f'<div class="ax-flow"><span class="ax-fl" aria-hidden="true"><i></i></span>{nodes}</div><ul class="ax-log">{log}</ul>{toast(d["toast"], None, 5)}')
    return window(slug, 'flow', d['name'], main, '600 1400 2200 3000 3900'), 0


def s_ai(slug, d):
    fields = ''.join(f'<div class="ap-tr" data-s="{i + 2}"><span class="ax-fk">{e(f["k"])}</span><span>{e(f["v"])}</span></div>' for i, f in enumerate(d['fields']))
    main = (f'<div class="ax-ai"><div class="ax-in"><span class="ap-k">{e(d["src"])}</span><p>{e(d["input"])}</p></div>'
            f'<div class="ax-proc" data-s="1"><span class="ap-bar"><i></i></span></div>'
            f'<div class="ap-tbl ax-out" style="--cols:minmax(0,.8fr) minmax(0,1.2fr)">{fields}</div></div>{toast(d["toast"], d.get("toast_app"), 6)}')
    return window(slug, 'ai', VIEW['ai'], main, '600 1300 1900 2500 3100 3900'), 0


def s_voice(slug, d):
    lines = ''.join(f'<li class="ax-vl" data-s="{i + 1}"><span class="ax-vt">0:{i * 7:02d}</span>{e(x)}</li>' for i, x in enumerate(d['lines']))
    bars = ''.join(f'<i style="--i:{i}"></i>' for i in range(32))
    main = (f'<div class="ap-h"><span>{e(d["name"])}</span><span class="ap-pill">{e(d["voice"])}</span></div>'
            f'<div class="ax-wave" aria-hidden="true">{bars}</div><ol class="ax-vls">{lines}</ol>{toast(d["toast"], None, 4)}')
    return window(slug, 'voice', d['name'], main, '600 2000 3400 4800'), 0


SC = {'chat': s_chat, 'mail': s_mail, 'grid': s_grid, 'cal': s_cal, 'kanban': s_kanban, 'flow': s_flow, 'ai': s_ai, 'voice': s_voice}


# ---------------- page ----------------
def flow_icon(text, own):
    for name in sorted(brand.ICONS, key=len, reverse=True):
        if name in text and name != ICONNAME[own]:
            return brand.icon(name, 'bi ax-si')
    return ''


def page(app, data):
    slug, _, disp, cat, what, ben, how, flow, rel = app
    name = NAME[slug]
    d = data[slug]
    scene, _ = SC[SCENE[slug]](slug, d['scene'])
    sprite = re.search(r'<svg class="ap-sprite".*?</svg>', (SEC / 'zespol.html').read_text(encoding='utf-8'), re.S).group(0)
    color = IG.color(slug)
    style = f' style="--c:{color}"' if color else ''
    L = [sprite, f'<article class="ax"{style}>']
    w = L.append
    # hero
    w('<section class="pf-hero ax-hero" id="aplikacja">')
    w(' <div class="wrap ax-hg">')
    w('  <div class="ax-ht">')
    w(f'   <nav class="ax-crumb" aria-label="Ścieżka" data-anim><a href="home/">Strona główna</a><i>/</i><a href="home/#integracje">Integracje</a><i>/</i><span aria-current="page">{e(name)}</span></nav>')
    w(f'   <div class="ax-id" data-anim style="--d:.05s"><span class="ax-logo">{bi(slug, "ax-lg")}</span><span class="ax-cat">{e(IG.CATN[cat])}</span></div>')
    w(f'   <h1 class="ax-h1" data-anim style="--d:.1s">Integracja <em>{e(name)}</em></h1>')
    w(f'   <p class="lead ax-lead" data-anim style="--d:.2s">{e(d["lead"])}</p>')
    w(f'   <div class="hero-cta ax-cta" data-anim style="--d:.3s"><a class="btn btn-blue" href="{WA}" target="_blank" rel="noopener">Omówmy integrację <span class="arr">→</span></a><a class="btn btn-line" href="#scenariusz">Zobacz przykład</a></div>')
    w('   <ul class="ax-pts" data-anim style="--d:.4s"><li>Oficjalne API i webhooki</li><li>Dostępy zostają u Ciebie</li><li>Opieka po wdrożeniu</li></ul>')
    w('  </div>')
    w(f'  <div class="ax-stage" data-anim style="--d:.25s" aria-hidden="true">{scene}</div>')
    w(' </div>')
    w('</section>')
    # what + benefits
    w('<section class="ax-sec ax-about" id="o-aplikacji">')
    w(' <div class="wrap ax-two">')
    w(f'  <div data-reveal><span class="eyebrow">O aplikacji</span><h2 class="h2">{e(name)} <em>w Twojej firmie</em></h2><p class="lead">{e(what)}</p></div>')
    w('  <div class="dt-card ax-ben" data-reveal style="--i:1"><h4>Co daje Twojej firmie</h4><ul class="dt-list">' + ''.join(f'<li>{e(x)}</li>' for x in ben) + '</ul></div>')
    w(' </div>')
    w('</section>')
    # use cases
    w('<section class="ax-sec ax-uses" id="mozliwosci">')
    w(' <div class="wrap">')
    w('  <div class="sec-head" data-reveal><span class="eyebrow">Możliwości</span><h2 class="h2">Co możemy <em>zautomatyzować</em></h2></div>')
    w('  <div class="ax-ug">')
    for i, u in enumerate(d['uses']):
        w(f'   <div class="ax-u" data-reveal style="--i:{i % 3}"><span class="ax-ui" aria-hidden="true"><svg class="ax-sv"><use href="#ap-i-{USE_IC[i % 6]}"/></svg></span><h3>{e(u["t"])}</h3><p>{e(u["d"])}</p></div>')
    w('  </div>')
    w(' </div>')
    w('</section>')
    # scenario
    w('<section class="ax-sec ax-scn" id="scenariusz">')
    w(' <div class="wrap">')
    w('  <div class="sec-head" data-reveal><span class="eyebrow">Przykład</span><h2 class="h2">Przykładowy <em>scenariusz</em></h2></div>')
    w('  <ol class="ax-steps" data-reveal style="--i:1">')
    for i, x in enumerate(flow):
        ic = bi(slug, 'bi ax-si') if i == 0 else flow_icon(x, slug)
        w(f'   <li class="ax-st" style="--i:{i}"><span class="ax-sn">{ic or f"{i + 1:02d}"}</span><p>{e(x)}</p></li>')
    w('  </ol>')
    w(' </div>')
    w('</section>')
    # how + security
    w('<section class="ax-sec ax-how" id="wdrozenie">')
    w(' <div class="wrap ax-two">')
    w('  <div data-reveal><span class="eyebrow">Wdrożenie</span><h2 class="h2">Jak to <em>integrujemy</em></h2>')
    w('   <ol class="dt-steps ax-hs">' + ''.join(f'<li>{e(x)}</li>' for x in how) + '</ol>')
    w(f'   <p class="ax-time"><svg class="ax-sv"><use href="#ap-i-bolt"/></svg><span>{e(IG.TIME)}</span></p></div>')
    w('  <div class="dt-card ax-sec-card" data-reveal style="--i:1"><h4>Bezpieczeństwo i dostęp</h4><ul class="dt-list">'
      '<li>Łączymy się przez oficjalne API i webhooki, z najwęższymi potrzebnymi uprawnieniami.</li>'
      '<li>Konta, klucze i dane zostają u Ciebie — w każdej chwili możesz odebrać dostęp.</li>'
      '<li>Przetwarzamy tylko dane potrzebne do działania integracji, zgodnie z RODO.</li></ul></div>')
    w(' </div>')
    w('</section>')
    # FAQ
    w('<section class="ax-sec ax-faq" id="pytania">')
    w(' <div class="wrap ax-two">')
    w('  <div data-reveal><span class="eyebrow">FAQ</span><h2 class="h2">Najczęstsze <em>pytania</em></h2><p class="lead">Nie ma tu Twojego pytania? Napisz — odpowiemy w ciągu kilku godzin.</p></div>')
    w('  <div class="faq-list" data-reveal style="--i:1">')
    for q in d['faq']:
        w(f'   <details class="q"><summary>{e(q["q"])}<span class="q-ic" aria-hidden="true"></span></summary><div class="q-a">{e(q["a"])}</div></details>')
    w('  </div>')
    w(' </div>')
    w('</section>')
    # related apps
    w('<section class="ax-sec ax-rel" id="powiazane">')
    w(' <div class="wrap">')
    w('  <div class="sec-head" data-reveal><span class="eyebrow">Integracje</span><h2 class="h2">Często łączymy <em>razem</em></h2></div>')
    w('  <div class="ax-rg">')
    for i, r in enumerate(rel):
        w(f'   <a class="ax-rc" href="integrations/{IG.URL[r]}/" data-reveal style="--i:{i}"><span class="ax-rl">{bi(r, "ax-lg")}</span><b>{e(NAME[r])}</b><small>{e(IG.CATN[IG.BY[r][3]])}</small><span class="ax-go">Zobacz integrację <span aria-hidden="true">→</span></span></a>')
    w('  </div>')
    w('  <p class="ax-all" data-reveal><a href="home/#integracje">Wszystkie integracje</a></p>')
    w(' </div>')
    w('</section>')
    w('</article>')
    title = f'Integracja {name}: automatyzacje i AI | Paweł Stelmakh'
    return slug, title, d['lead'], '\n'.join(L), name


def pages():
    data = json.loads((SEC / 'integracje_pages.json').read_text(encoding='utf-8'))
    for slug, v in IG.MORE.items():                 # the 70 new apps carry their page copy in integracje_more_*.json
        data[slug] = v
        SCENE[slug] = v['scene_type']
    out = []
    for app in IG.APPS:
        if app[0] not in data:
            continue
        slug, title, desc, body, crumb = page(app, data)
        out.append((IG.URL[slug], title, desc, body, crumb))
    return out


if __name__ == '__main__':
    ps = pages()
    print(len(ps), 'app pages;', sum(len(p[3]) for p in ps) // len(ps or [1]), 'bytes per page body')
