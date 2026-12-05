#!/usr/bin/env python3
"""Generator sekcji Rozwiązania -> redesign/sections/rozwiazania.html
(zakładki, 7 scen w stylu prawdziwych aplikacji, karty usług i 22 okna szczegółów).
Każda scena to te same komponenty z inną treścią; kroki animacji: data-s / data-e / data-o / data-cur / data-tap / data-fly.
"""
import pathlib

OUT = pathlib.Path('/Users/pauls/claude-projects/personal-page/redesign/sections/rozwiazania.html')

I = {
    'home': '<path d="M4 11 12 4l8 7v8.5H4z"/><path d="M10 19.5v-5h4v5"/>',
    'chat': '<path d="M4 5.5h16v10H9l-5 4z"/>',
    'users': '<circle cx="9" cy="8.5" r="3.2"/><path d="M3.5 19c.6-3.2 2.8-5 5.5-5s4.9 1.8 5.5 5"/><path d="M15.5 5.6a3 3 0 0 1 0 5.8M17.5 14.2c1.6.6 2.6 2.2 3 4.8"/>',
    'chart': '<path d="M4 20V4M4 20h16"/><path d="m7.5 15 3.5-4 3 2.5 4.5-6"/>',
    'bolt': '<path d="M13 2.5 5 13.5h6.5l-1 8 8.5-11.5H12.5z"/>',
    'doc': '<path d="M6 3.5h8l4 4v13H6z"/><path d="M14 3.5v4h4M9 12h6M9 16h4"/>',
    'kanban': '<rect x="3.5" y="4" width="17" height="16" rx="2.5"/><path d="M9.2 4v16M14.8 4v10"/>',
    'web': '<rect x="3" y="4.5" width="18" height="15" rx="2.5"/><path d="M3 9h18"/>',
    'video': '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m10.5 9.5 4 2.5-4 2.5z"/>',
    'set': '<circle cx="12" cy="12" r="3"/><path d="M12 3v2.5M12 18.5V21M3 12h2.5M18.5 12H21M5.6 5.6l1.8 1.8M16.6 16.6l1.8 1.8M5.6 18.4l1.8-1.8M16.6 7.4l1.8-1.8"/>',
    'search': '<circle cx="11" cy="11" r="6"/><path d="m20 20-4.5-4.5"/>',
    'chev': '<path d="m9 6 6 6-6 6"/>',
    'down': '<path d="m6 9 6 6 6-6"/>',
    'check': '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    'bell': '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20.5h4"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/>',
    'send': '<path d="M21 3.5 3 10.5l7 2.5 2.5 7z"/><path d="m10 13 4-4"/>',
    'sheet': '<rect x="3.5" y="4" width="17" height="16" rx="2"/><path d="M3.5 9.5h17M3.5 15h17M9.5 4v16"/>',
    'card': '<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M3 10h18M7 15h4"/>',
    'shield': '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.2 7.5 9.5 4.3-1.3 7.5-4.9 7.5-9.5V6z"/><path d="m8.6 12 2.4 2.4 4.5-4.9"/>',
    'box': '<path d="M3.5 7.5 12 3l8.5 4.5v9L12 21l-8.5-4.5z"/><path d="M3.5 7.5 12 12l8.5-4.5M12 12v9"/>',
    'spark': '<path d="M12 3.5l1.9 5.1 5.1 1.9-5.1 1.9-1.9 5.1-1.9-5.1L5 10.5l5.1-1.9z"/>',
    'filter': '<path d="M3.5 5h17l-6.5 8v6l-4-2v-4z"/>',
    'clip': '<path d="m20 11.5-7.8 7.8a5 5 0 0 1-7-7l8.4-8.4a3.4 3.4 0 0 1 4.8 4.8l-8.3 8.3a1.7 1.7 0 0 1-2.4-2.4L15.4 7"/>',
    'phone': '<rect x="7" y="3" width="10" height="18" rx="2.5"/><path d="M11 18h2"/>',
    'desk': '<rect x="3" y="4.5" width="18" height="12" rx="2"/><path d="M8 20h8M12 16.5V20"/>',
    'sync': '<path d="M20 12a8 8 0 0 1-14 5.3M4 12a8 8 0 0 1 14-5.3"/><path d="M18 3v4h-4M6 21v-4h4"/>',
    'cart': '<path d="M5 8h14l-1 12H6z"/><path d="M9 8V6.5a3 3 0 0 1 6 0V8"/>',
    'pulse': '<path d="M3 12h4l2.5-6 4 12 2.5-6H21"/>',
    'folder': '<path d="M3.5 6.5A1.5 1.5 0 0 1 5 5h4.5l2 2.5H19a1.5 1.5 0 0 1 1.5 1.5v8.5A1.5 1.5 0 0 1 19 19H5a1.5 1.5 0 0 1-1.5-1.5z"/>',
    'scan': '<path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16"/><path d="M8 10h8M8 14h5"/>',
    'globe': '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.5 2.6 3.6 5.4 3.6 8.5s-1.1 5.9-3.6 8.5c-2.5-2.6-3.6-5.4-3.6-8.5s1.1-5.9 3.6-8.5z"/>',
    'image': '<rect x="3.5" y="4.5" width="17" height="15" rx="3"/><circle cx="9" cy="10" r="1.8"/><path d="m4 18 5-5 4 4 3-3 4.5 4.5"/>',
    'dl': '<path d="M12 4v11M7.5 10.5 12 15l4.5-4.5M5 19.5h14"/>',
    'play': '<path d="m8 5.5 11 6.5-11 6.5z"/>',
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    'link': '<path d="m9 15 6-6"/><path d="m10.5 6.5 1.8-1.8a4 4 0 0 1 5.7 5.7l-1.8 1.8M13.5 17.5l-1.8 1.8a4 4 0 0 1-5.7-5.7l1.8-1.8"/>',
    'pin': '<path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>',
    'tool': '<path d="M14.5 6.5a4 4 0 0 0 5 5L12 19a2.1 2.1 0 0 1-3-3z"/><path d="M14.5 6.5 17 4l3 3-2.5 2.5"/>',
    'list': '<path d="M9 6h11M9 12h11M9 18h11"/><path d="M4.5 6h.01M4.5 12h.01M4.5 18h.01"/>',
    'mic': '<rect x="9" y="3.5" width="6" height="11" rx="3"/><path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v2.5"/>',
    'cc': '<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M10.5 10.2a2.2 2.2 0 1 0 0 3.6M16.5 10.2a2.2 2.2 0 1 0 0 3.6"/>',
    'type': '<path d="M5 6.5V5h14v1.5M12 5v14M9.5 19h5"/>',
    'cube': '<path d="M12 3 4 7.5v9L12 21l8-4.5v-9z"/><path d="m4 7.5 8 4.5 8-4.5M12 12v9"/>',
    'layers': '<path d="m12 4 8.5 4.5L12 13 3.5 8.5z"/><path d="m3.5 12.5 8.5 4.5 8.5-4.5M3.5 16.5 12 21l8.5-4.5"/>',
    'rotate': '<path d="M20 12a8 8 0 1 1-2.3-5.7"/><path d="M20 4v4.5h-4.5"/>',
    'map': '<path d="M9 4 3.5 6v14L9 18l6 2 5.5-2V4L15 6z"/><path d="M9 4v14M15 6v14"/>',
    'route': '<circle cx="6" cy="18" r="2"/><circle cx="18" cy="6" r="2"/><path d="M8 18h7a3.5 3.5 0 0 0 0-7H9a3.5 3.5 0 0 1 0-7h7"/>',
    'mount': '<path d="m3 19 6.5-11 4 6.5 2.5-4L21 19z"/>',
    'ar': '<path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16"/><path d="M12 7.5 8 9.75v4.5L12 16.5l4-2.25v-4.5z"/>',
    'wand': '<path d="m4 20 11-11M14 4v2M18.5 5.5 17 7M20 10h-2M11 3.5l.6 1.4M4.5 9.5l1.4.6"/><path d="m13.5 7.5 3 3"/>',
}


USED = set()


def ic(n, c='sol-i'):
    USED.add(n)
    return f'<svg class="{c}"><use href="#sol-ic-{n}"/></svg>'


def sprite():
    sy = ''.join(f'<symbol id="sol-ic-{n}" viewBox="0 0 24 24">{I[n]}</symbol>' for n in sorted(USED))
    return f'<svg class="sol-sprite" width="0" height="0" aria-hidden="true" focusable="false">{sy}</svg>'


CUR = '<span class="sol-cur"><svg viewBox="0 0 20 22"><path d="M3 2v15.6l4.1-3.9 2.9 6.2 2.7-1.3-2.9-6.1H16z"/></svg><i></i></span>'


def pill(t, k='', a=''):
    return f'<span class="sol-pill{" is-" + k if k else ""}"{a}><i></i>{t}</span>'


def av(ini, h=''):
    return f'<span class="sol-av{" sol-c" + str(h) if h else ""}">{ini}</span>'


def tick():
    return f'<span class="sol-tick">{ic("check")}</span>'


def fv(val, s, w='70%', cls=''):
    """pole: szary pasek -> wartość (w kroku s)"""
    return f'<span class="sol-f-v{cls}" data-s="{s}" style="--w:{w}"><span class="sol-f-txt">{val}</span></span>'


def toast(icon, t, s, step, extra='', cls=''):
    return (f'<div class="sol-toast sol-x{cls}" data-s="{step}"><span class="sol-toast-ic">{ic(icon)}</span>'
            f'<span class="sol-toast-b"><b>{t}</b><span>{s}</span>{extra}</span></div>')


SIDE = ['home', 'chat', 'users', 'bolt', 'doc', 'chart', 'set']


def side_for(active):
    out = []
    for n in ['home', active, 'chat', 'users', 'chart', 'set']:
        if n not in out:
            out.append(n)
    return out[:6]


def app(crumbs, active, main, user='AK', top_extra=''):
    cr = ''.join(f'<span>{c}</span>{ic("chev", "sol-chev")}' for c in crumbs[:-1]) + f'<b>{crumbs[-1]}</b>'
    side = ''.join(f'<i{" class=\"on\"" if n == active else ""}>{ic(n)}</i>' for n in side_for(active))
    return (f'<div class="sol-app"><div class="sol-top"><span class="sol-logo"></span><span class="sol-crumb">{cr}</span><span class="sol-sp"></span>'
            f'<span class="sol-srch">{ic("search")}<span>Szukaj</span><kbd>⌘K</kbd></span>{top_extra}{av(user, 3)}</div>'
            f'<div class="sol-bd"><span class="sol-side">{side}</span>{main}</div></div>')


def scene(kind, t, body, extra=''):
    return f'<div class="sol-sc sol-{kind}{extra}" data-t="{t}">{body}{CUR}</div>'


# ------------------------------------------------------------------ 1 · czat
def chat(d):
    n = d['new']
    rows = (f'<div class="sol-li sol-x" data-s="1" data-cur="1" data-tap="2" data-o="2">{av(n[1], 1)}<span class="sol-li-b"><span class="sol-li-t"><b>{n[0]}</b><small>{n[4]}</small></span>'
            f'<span class="sol-li-s">{n[3]}</span>{pill(n[2])}</span><i class="sol-unread"></i></div>')
    for k, o in enumerate(d['old']):
        rows += (f'<div class="sol-li sol-push" data-s="1">{av(o[1], 2 + k % 2)}<span class="sol-li-b"><span class="sol-li-t"><b>{o[0]}</b><small>{o[4]}</small></span>'
                 f'<span class="sol-li-s">{o[3]}</span>{pill(o[2])}</span></div>')
    ls = f'<div class="sol-ls"><div class="sol-ls-h"><b>{d["inbox"]}</b>{pill(d["inbox_n"], "acc")}</div>{rows}</div>'
    att = f'<span class="sol-att">{ic("clip")}<span>{d["att"]}</span></span>' if d.get('att') else ''
    c = d['card']
    if c[0] == 'prod':
        card = (f'<span class="sol-pc"><span class="sol-pc-img"></span><span class="sol-pc-b"><b>{c[1]}</b><small>{c[2]}</small></span>'
                f'<span class="sol-pc-btn">{c[3]}</span></span>')
    elif c[0] == 'doc':
        card = f'<span class="sol-pc"><span class="sol-pc-ic">{ic("doc")}</span><span class="sol-pc-b"><b>{c[1]}</b><small>{c[2]}</small></span><span class="sol-pc-btn sol-pc-ghost">{c[3]}</span></span>'
    else:
        card = '<span class="sol-pc sol-pc-l">' + ''.join(f'<span><i>{k + 1}</i>{x}</span>' for k, x in enumerate(c[1:])) + '</span>'
    chips = ''.join(f'<span class="sol-chip"{" data-cur=\"6\" data-tap=\"7\" data-o=\"7\"" if k == d["pick"] else ""}>{x}</span>' for k, x in enumerate(d['chips']))
    typ = '<span class="sol-typ sol-x" data-s="{0}" data-e="{1}"><i></i><i></i><i></i></span>'
    thr = (f'<div class="sol-thr"><div class="sol-thr-h">{av(n[1], 1)}<span><b>{n[0]}</b><small>{d["chan"]}</small></span>{pill(d["ai"], "acc is-live")}</div>'
           f'<div class="sol-thr-b"><div class="sol-msg is-in sol-x" data-s="2"><span>{d["q"]}</span>{att}</div>'
           f'<div class="sol-row">{typ.format(3, 4)}<div class="sol-msg is-ai sol-x" data-s="4"><span>{d["a1"]}</span>{card}</div></div>'
           f'<div class="sol-row">{typ.format(5, 6)}<div class="sol-msg is-ai sol-x" data-s="6"><span>{d["a2"]}</span><span class="sol-chips">{chips}</span></div></div>'
           f'<div class="sol-sys sol-x" data-s="8">{tick()}<span>{d["sys"]}</span></div></div>'
           f'<div class="sol-cmp"><span>{d["cmp"]}</span><i>{ic("send")}</i></div></div>')
    kv = ''.join(f'<div class="sol-kv"><span>{l}</span>{fv(v, s, w)}</div>' for l, v, s, w in d['fields'])
    st = d['status']
    pn = (f'<div class="sol-pn"><div class="sol-pn-h">{av(n[1], 1)}<b>{n[0]}</b><small>{d["pn_sub"]}</small></div>'
          f'<div class="sol-kv"><span>{d["st_l"]}</span><span class="sol-sw"><span class="sol-xo" data-e="8">{pill(st[0])}</span><span class="sol-x" data-s="8">{pill(st[1], "ok")}</span></span></div>{kv}</div>')
    main = f'<div class="sol-main sol-m-chat">{ls}{thr}{pn}</div>'
    body = app(d['crumbs'], 'chat', main) + toast(d['toast'][0], d['toast'][1], d['toast'][2], 9)
    return scene('chat', '300 1000 1800 2800 3700 4600 5500 6200 7000', body)


# ------------------------------------------------------------------ 2 · automatyzacja
NODE_POS = [(3.4, 5.6), (14, 5.6), (24.6, 5.6), (38, 2.2), (38, 9.6)]
EDGES = [('M51 56H123', 4), ('M157 56H229', 6), ('M263 56H300Q310 56 310 46V32Q310 22 320 22H363', 8), ('M263 56H300Q310 56 310 66V86Q310 96 320 96H363', 8)]


def flow(d):
    on = [2, 4, 6, 8, 8]
    svg = '<svg class="sol-fh" viewBox="0 0 440 140">' + ''.join(f'<path class="sol-e" d="{p}"/>' for p, _ in EDGES) + \
          ''.join(f'<path class="sol-ea" data-o="{o}" d="{p}"/>' for p, o in EDGES) + '</svg>'
    nodes = ''
    for k, ((icn, t, s), (x, y)) in enumerate(zip(d['nodes'], NODE_POS)):
        nodes += (f'<div class="sol-nd sol-nd{k + 1}" data-o="{on[k]}" style="--l:{x - 5:.1f}em;--t:{y - 1.7:.1f}em"><span class="sol-nd-ic">{ic(icn)}<span class="sol-nd-ok">{ic("check")}</span></span>'
                  f'<span class="sol-nd-tx"><span class="sol-nd-t">{t}</span><span class="sol-nd-s">{s}</span></span></div>')
    tb = (f'<div class="sol-tb"><b class="sol-tb-t">{d["name"]}</b><span class="sol-sw"><span class="sol-x" data-s="2" data-e="9">{pill("W toku", "acc is-live")}</span>'
          f'<span class="sol-x" data-s="9">{pill(d["ok"], "ok")}</span></span><span class="sol-sp"></span><span class="sol-tgl"><i></i><span>Aktywny</span></span>'
          f'<span class="sol-btn" data-cur="1" data-tap="2">{ic("play")}<span>Testuj</span></span></div>')
    ex = d['execs']
    rows = (f'<div class="sol-tr sol-x" data-s="9"><span class="sol-mono">{ex[0][0]}</span><span>teraz</span><span>{pill("Sukces", "ok")}</span><span class="sol-mono">{ex[0][1]}</span></div>')
    rows += ''.join(f'<div class="sol-tr sol-push" data-s="9"><span class="sol-mono">{a}</span><span>{b}</span><span>{pill("Sukces", "ok")}</span><span class="sol-mono">{c}</span></div>' for a, b, c in ex[1:])
    tbl = (f'<div class="sol-tbl sol-exl" style="--cols:5em minmax(0,1fr) 7.5em 4.5em"><div class="sol-tr sol-trh"><span>Nr</span><span>Start</span><span>Status</span><span>Czas</span></div>{rows}</div>')
    main = f'<div class="sol-main sol-m-flow">{tb}<div class="sol-cv"><div class="sol-cvi">{svg}{nodes}</div></div>{tbl}</div>'
    body = app(d['crumbs'], 'bolt', main) + toast(d['toast'][0], d['toast'][1], d['toast'][2], 10)
    return scene('flow', '300 1000 1700 2300 2900 3500 4100 4700 5400 6100', body)


# ------------------------------------------------------------------ 3 · dokument
def doc(d):
    sel = d['sel']
    opts = ''.join(f'<span class="sol-op"{" data-cur=\"3\" data-o=\"3\"" if k == sel[3] else ""}>{o}</span>' for k, o in enumerate(sel[2]))
    pick = sel[2][sel[3]]
    fields = ''.join(f'<span class="sol-fld"><span class="sol-fld-l">{l}</span><span class="sol-inp">{fv(v, s, w)}{"<i class=\"sol-ai sol-x\" data-s=\"" + str(s) + "\">AI</i>" if d.get("ai") else ""}</span></span>'
                     for l, v, s, w in d['form'])
    fm = (f'<div class="sol-fm"><b class="sol-fm-t">{d["form_t"]}</b>'
          f'<span class="sol-fld"><span class="sol-fld-l">{sel[0]}</span><span class="sol-sel" data-cur="1" data-tap="2"><span class="sol-sw"><span class="sol-ph sol-xo" data-e="4">{sel[1]}</span><span class="sol-x" data-s="4">{pick}</span></span>{ic("down")}</span>'
          f'<span class="sol-dd sol-x" data-s="2" data-e="4">{opts}</span></span>{fields}'
          f'<span class="sol-src sol-x" data-s="5">{ic(d["src"][0])}<span>{d["src"][1]}</span></span>'
          f'<span class="sol-btn is-pri sol-gen" data-cur="7" data-tap="8">{ic(d["btn"][0])}<span>{d["btn"][1]}</span></span></div>')
    k = d.get('kind', 'a4')
    if k == 'rcpt':
        lines = ''.join(f'<span class="sol-rl{" sol-rl-b" if b else ""}"><span>{a}</span><span>{v}</span>{"<i class=\"sol-hl sol-x\" data-s=\"" + str(h) + "\"></i>" if h else ""}</span>'
                        for a, v, h, b in d['lines'])
        paper = (f'<div class="sol-a4 sol-rc sol-x" data-s="4"><span class="sol-rc-t">{d["title"]}</span>{lines}<span class="sol-scan"></span>'
                 f'<div class="sol-stamp sol-x" data-s="8">{ic("check")}<span>{d["stamp"]}</span></div></div>')
    else:
        rows = ''.join(f'<div class="sol-f{" sol-f2" if l2 else ""}"><span class="sol-f-l">{l}</span>{fv(v, s, w)}</div>' for l, v, s, w, l2 in d['rows'])
        tags = ''
        if d.get('tags'):
            tags = '<div class="sol-a4-tags">' + ''.join(f'<span class="sol-x" data-s="{s}">{t}</span>' for t, s in d['tags']) + '</div>'
        paper = (f'<div class="sol-a4"><div class="sol-a4-h"><span class="sol-a4-logo"></span><span class="sol-a4-t">{d["title"]}</span><span class="sol-a4-no sol-mono">{d["no"]}</span></div>'
                 f'{tags}<div class="sol-fs">{rows}</div><div class="sol-a4-sig"><span>{d["sig"][0]}</span><span>{d["sig"][1]}</span></div>'
                 f'<div class="sol-stamp sol-x" data-s="8">{ic("check")}<span>{d["stamp"]}</span></div></div>')
    pv = (f'<div class="sol-pvw"><div class="sol-pvtb"><b>{d["title_s"]}</b><span class="sol-btn is-pri" data-cur="7" data-tap="8">{d["btn"][1]}</span></div>'
          f'<div class="sol-pvs">{paper}</div></div>')
    main = f'<div class="sol-main sol-m-doc">{fm}{pv}</div>'
    body = app(d['crumbs'], 'doc', main) + toast(d['toast'][0], d['toast'][1], d['toast'][2], 9)
    return scene('doc', '300 1000 1700 2300 3000 3800 4600 5200 6100', body)


# ------------------------------------------------------------------ 4 · CRM
def kanban(d):
    cols = ''
    for ci, c in enumerate(d['cols']):
        cnt = c['n']
        n_html = f'<b class="sol-cnt" data-from="{str(cnt[0]).replace("&nbsp;", "")}" data-at="{cnt[2]}">{cnt[1]}</b>' if len(cnt) == 3 else f'<b>{cnt[0]}</b>'
        sm = c['sum']
        s_html = f'<b class="sol-cnt" data-from="{str(sm[0]).replace("&nbsp;", "")}" data-at="{sm[2]}">{sm[1]}</b>' if len(sm) == 3 else f'<b>{sm[0]}</b>'
        cards = ''
        for cd in c['cards']:
            role = cd.get('role', '')
            foot = f'<span class="sol-dl-f"><span class="sol-mono">{cd["v"]}</span>{pill(*cd["pill"]) if cd.get("pill") else ""}{av(cd["ini"], cd.get("h", 2))}</span>'
            if cd.get('chip'):
                foot = f'<span class="sol-sw sol-dl-sw"><span class="sol-xo" data-e="{cd["chip"][1]}">{foot}</span><span class="sol-dl-chip sol-x" data-s="{cd["chip"][1]}">{ic(cd["chip"][2])}<span>{cd["chip"][0]}</span></span></span>'
            inner = f'<b>{cd["t"]}</b><small>{ic(cd.get("si", "link"))}<span>{cd["s"]}</span></small>{foot}'
            if role == 'new':
                cards += f'<div class="sol-dl sol-x sol-dl-new" data-s="1">{inner}</div>'
            elif role == 'push':
                cards += f'<div class="sol-dl sol-push" data-s="1">{inner}</div>'
            elif role == 'drag':
                cards += f'<div class="sol-dl sol-drag" data-cur="2" data-tap="3" data-o="3" data-fly="4" data-dst="sol-drop">{inner}</div>'
            else:
                cards += f'<div class="sol-dl">{inner}</div>'
        if c.get('drop'):
            cards += '<div class="sol-drop sol-x" data-s="3" data-e="5" data-cur="4"></div>'
        cols += (f'<div class="sol-col sol-col{ci + 1}"><div class="sol-col-h"><b>{c["name"]}</b><span class="sol-col-n">{n_html}</span>'
                 f'<span class="sol-col-s sol-mono">{s_html} zł</span></div>{cards}</div>')
    tb = (f'<div class="sol-tb"><b class="sol-tb-t">{d["name"]}</b><span class="sol-seg"><span class="on">{ic("kanban")}<span>Tablica</span></span><span>{ic("list")}<span>Lista</span></span></span>'
          f'<span class="sol-sp"></span><span class="sol-chipf">{ic("filter")}<span>{d["filter"]}</span></span><span class="sol-btn is-pri">{ic("plus")}<span>{d["add"]}</span></span></div>')
    main = f'<div class="sol-main sol-m-crm">{tb}<div class="sol-cols">{cols}</div></div>'
    body = app(d['crumbs'], 'users', main) + toast(d['toast'][0], d['toast'][1], d['toast'][2], 6)
    return scene('crm', '300 1100 1800 2400 3300 4100 5000', body)


# ------------------------------------------------------------------ 5 · panel
GID = [0]


def chart_paths(vals, ymax):
    n = len(vals)
    pts = [(i * 300 / (n - 1), 100 - v / ymax * 100) for i, v in enumerate(vals)]
    d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for i in range(n - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f'C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d, d + 'V100H0Z', pts


def table(cols, head, rows, new=None, ns=5, cls=''):
    r = ''
    if new:
        r += '<div class="sol-tr sol-x" data-s="%d">%s</div>' % (ns, ''.join(new))
    r += ''.join('<div class="sol-tr%s"%s>%s</div>' % (' sol-push' if new else '', f' data-s="{ns}"' if new else '', ''.join(x)) for x in rows)
    return f'<div class="sol-tbl{cls}" style="--cols:{cols}"><div class="sol-tr sol-trh">{"".join("<span>" + h + "</span>" for h in head)}</div>{r}</div>'


def dash(d):
    GID[0] += 1
    kp = ''
    for l, v, u, dl in d['kpis']:
        dlt = f'<span class="sol-dlt{" is-dn" if dl.startswith("−") else ""}">{dl}</span>' if dl else ''
        num = v.replace('&nbsp;', '').isdigit()
        vv = f'<b class="sol-cnt" data-from="0" data-at="1">{v}</b>' if num else f'<b>{v}</b>'
        kp += f'<div class="sol-k"><span class="sol-k-l">{l}</span><span class="sol-k-v">{vv}{u}</span>{dlt}</div>'
    ch = ''
    if d.get('chart'):
        c = d['chart']
        line, area, pts = chart_paths(c['vals'], c['ymax'])
        hx, hy = pts[c['hover']][0] / 3, pts[c['hover']][1]
        grid = ''.join(f'<i style="top:{100 - v / c["ymax"] * 100:.2f}%"></i>' for v, _ in c['ticks'])
        yl = ''.join(f'<span style="top:{100 - v / c["ymax"] * 100:.2f}%">{t}</span>' for v, t in c['ticks'])
        n = len(c['vals'])
        xl = ''.join(f'<span style="left:{i / (n - 1) * 100:.2f}%">{t}</span>' for i, t in c['xl'])
        g = f'sol-g{GID[0]}'
        ch = (f'<div class="sol-cc sol-chart"><div class="sol-cc-h"><b>{c["t"]}</b><span class="sol-lg"><i></i>{c["lg"]}</span></div>'
              f'<div class="sol-plot"><span class="sol-yl">{yl}</span><div class="sol-pa"><span class="sol-gl">{grid}</span>'
              f'<span class="sol-rvo" data-o="2"><span class="sol-rvi" data-o="2"><svg viewBox="0 0 300 100" preserveAspectRatio="none"><defs><linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--a2);stop-opacity:.22"/><stop offset="1" style="stop-color:var(--a2);stop-opacity:0"/></linearGradient></defs>'
              f'<path class="sol-ar" fill="url(#{g})" d="{area}"/><path class="sol-ln" d="{line}"/></svg></span></span>'
              f'<span class="sol-hx sol-x" data-s="4" style="left:{hx:.2f}%"></span><span class="sol-hd sol-x" data-s="4" style="left:{hx:.2f}%;top:{hy:.2f}%"></span>'
              f'<span class="sol-hp" data-cur="3" style="left:{hx:.2f}%;top:{hy:.2f}%"></span>'
              f'<span class="sol-tip" style="left:{hx:.2f}%;top:{hy:.2f}%"><span class="sol-x" data-s="4"><small>{c["tip"][0]}</small><b>{c["tip"][1]}</b></span></span></div>'
              f'<span class="sol-xl">{xl}</span></div></div>')
    t = d['table']
    tb = f'<div class="sol-cc sol-tc"><div class="sol-cc-h"><b>{t["t"]}</b><small>{t["more"]}</small></div>{table(t["cols"], t["head"], t["rows"], t.get("new"))}</div>'
    hd = (f'<div class="sol-dbh"><b>{d["title"]}</b>{pill(d["range"])}<span class="sol-sp"></span>'
          f'<span class="sol-btn">{ic("dl")}<span>Eksport</span></span></div>')
    main = f'<div class="sol-main sol-m-dash{" sol-nochart" if not ch else ""}">{hd}<div class="sol-kpis">{kp}</div><div class="sol-dbg">{ch}{tb}</div></div>'
    body = app(d['crumbs'], 'chart', main) + toast(d['toast'][0], d['toast'][1], d['toast'][2], 6, cls=' sol-toast-a')
    return scene('dash', '300 1000 2600 3300 4300 5300', body)


def tdc(txt, cls=''):
    return f'<span class="{cls}">{txt}</span>' if cls else f'<span>{txt}</span>'


def who(ini, name, h=2):
    return f'<span class="sol-who">{av(ini, h)}<span>{name}</span></span>'


# ------------------------------------------------------------------ 6 · strona
def web(d):
    ly = ''.join(f'<span class="sol-ly-r{" sol-ly-tap" if k == d["tap"] else ""}"{" data-cur=\"2\" data-tap=\"3\" data-o=\"3\"" if k == d["tap"] else ""}>{ic(i)}<span>{t}</span></span>' for k, (i, t) in enumerate(d['layers']))
    ly = f'<div class="sol-ly"><b class="sol-ly-t">{d["ly_t"]}</b>{ly}<span class="sol-ly-add">{ic("plus")}<span>Dodaj sekcję</span></span></div>'
    p = d['page']
    nav = (f'<div class="sol-wn sol-x" data-s="1"><span class="sol-wn-logo"></span><span class="sol-wn-name">{p["brand"]}</span>'
           + ''.join(f'<span class="sol-wn-l">{x}</span>' for x in p['links']) + f'<span class="sol-wn-btn">{p["nav_btn"]}</span></div>')
    hero = (f'<div class="sol-wh sol-x" data-s="1"><div><span class="sol-wh-k">{p["kick"]}</span><span class="sol-wh-t">{p["h"]}</span><span class="sol-wh-p">{p["p"]}</span>'
            f'<span class="sol-wh-btn">{p["cta"]}</span></div><span class="sol-wh-img"></span></div>')
    sec = p['sec']
    if sec[0] == 'cards':
        inner = ''.join(f'<span class="sol-wc-c"><i>{ic(i)}</i><b>{t}</b><small>{s}</small></span>' for i, t, s in sec[2])
    elif sec[0] == 'shop':
        inner = ''.join(f'<span class="sol-wc-c sol-wc-p"><i></i><b>{t}</b><small>{s}</small></span>' for t, s in sec[2])
    else:
        inner = ''.join(f'<span class="sol-wc-q"><b>{t}</b>{ic("plus")}</span>' for t in sec[2])
    sect = f'<div class="sol-wc sol-wc-{sec[0]} sol-x" data-s="3"><span class="sol-wc-tag">{sec[1]}</span>{inner}</div>'
    e = d['end']
    if e[0] == 'rings':
        rows = ''.join(f'<span class="sol-ring"><span class="sol-rg"><svg viewBox="0 0 40 40"><circle class="sol-rg-b" cx="20" cy="20" r="16"/><circle class="sol-rg-f" data-o="6" cx="20" cy="20" r="16" pathLength="100"/></svg><b>{v}</b></span><span>{t}</span></span>' for t, v in e[2])
    else:
        rows = ''.join(f'<span class="sol-ck">{tick()}<span>{t}</span></span>' for t in e[2])
    end = f'<div class="sol-end sol-end-{e[0]} sol-x" data-s="6"><b class="sol-end-t">{e[1]}</b>{rows}</div>'
    tb = (f'<div class="sol-tb sol-wtb"><span class="sol-seg"><span class="on">{ic("desk")}</span><span>{ic("phone")}</span></span><span class="sol-url">{ic("globe")}<span>{d["url"]}</span></span>'
          f'<span class="sol-sp"></span><span class="sol-btn sol-btn-pv">{ic("play")}<span>Podgląd</span></span>'
          f'<span class="sol-btn is-pri" data-cur="4" data-tap="5"><span class="sol-sw"><span class="sol-xo" data-e="6">Opublikuj</span><span class="sol-x" data-s="6">Opublikowano</span></span></span>'
          f'<span class="sol-prog sol-x" data-s="5" data-e="6"><i></i></span></div>')
    main = (f'<div class="sol-main sol-m-web">{tb}<div class="sol-wb">{ly}<div class="sol-cvs"><div class="sol-page{" sol-page-dark" if p.get("dark") else ""}">{nav}{hero}{sect}</div>{end}</div></div></div>')
    body = app(d['crumbs'], 'web', main) + toast(d['toast'][0], d['toast'][1], d['toast'][2], 7)
    return scene('web', '300 1100 1800 2600 3300 4400 5300', body)


# ------------------------------------------------------------------ 7 · wideo
def video(d):
    fm = ''.join(f'<span{" data-cur=\"1\" data-tap=\"2\" data-o=\"2\"" if k == d["pick"] else ""}{" class=\"on\" data-e=\"2\"" if k == 0 else ""}>{x}</span>' for k, x in enumerate(d['seg']))
    tb = (f'<div class="sol-tb"><b class="sol-tb-t">{d["name"]}</b><span class="sol-seg sol-fmt">{fm}</span><span class="sol-sp"></span>'
          f'<span class="sol-btn is-pri" data-cur="3" data-tap="4">{ic("dl")}<span>Eksportuj</span></span></div>')
    if d['kind'] == 'film':
        words = ' '.join(f'<i style="--n:{k}">{w}</i>' for k, w in enumerate(d['words'].split()))
        pv = (f'<div class="sol-pv"><span class="sol-pv-bg"><i></i><i></i><i></i></span><span class="sol-crop sol-x" data-s="2"></span>'
              f'<span class="sol-rec"><span class="sol-dot"></span><span>{d["rec"]}</span></span><p class="sol-sub">{words}</p><span class="sol-tcd sol-mono">{d["tc"]}</span></div>')
        side = ''.join(f'<span class="sol-pr"><span class="sol-pr-l">{l}</span><span class="sol-pr-v">{ic(i)}<span>{v}</span></span></span>' for l, i, v in d['props'])
        ruler = ''.join(f'<span>{t}</span>' for t in d['ruler'])
        clips = ''.join(f'<i style="flex:{f}"><span>{t}</span></i>' for f, t in d['clips'])
        tl = (f'<div class="sol-tl"><div class="sol-ru"><span class="sol-tr-l"></span><span class="sol-ru-t">{ruler}</span></div>'
              f'<div class="sol-trk"><span class="sol-tr-l">Wideo</span><span class="sol-lane sol-clips">{clips}</span></div>'
              f'<div class="sol-trk"><span class="sol-tr-l">Lektor</span><span class="sol-lane sol-wave">{"<i></i>" * 40}</span></div>'
              f'<div class="sol-trk sol-trk3"><span class="sol-tr-l">Napisy</span><span class="sol-lane sol-caps"><i></i><i></i><i></i><i></i><i></i></span></div>'
              f'<span class="sol-ph"></span></div>')
    else:  # zdjęcia produktowe
        pv = (f'<div class="sol-pv sol-pv-ph"><span class="sol-chk"></span><span class="sol-ph-bg sol-xo" data-e="2"></span><span class="sol-ph-w sol-x" data-s="2"></span>'
              f'<span class="sol-prd"><i></i><i></i></span><span class="sol-rec"><span class="sol-dot"></span><span>{d["rec"]}</span></span><span class="sol-tcd sol-mono">{d["tc"]}</span></div>')
        side = ''.join(f'<span class="sol-pr"><span class="sol-pr-l">{l}</span><span class="sol-pr-v">{ic(i)}<span>{v}</span></span></span>' for l, i, v in d['props'])
        th = ''.join(f'<span class="sol-th-i" style="--k:{k}"><i></i><span class="sol-th-ok sol-x" data-s="{4 if k < 3 else 5}">{ic("check")}</span></span>' for k in range(8))
        tl = f'<div class="sol-tl sol-batch"><div class="sol-ru"><span class="sol-batch-l">{d["batch"]}</span></div><div class="sol-thumbs">{th}</div></div>'
    side = f'<div class="sol-vside"><b class="sol-vside-t">{d["side_t"]}</b>{side}</div>'
    ex = d['export']
    bar = '<span class="sol-bar"><i></i></span>'
    tst = (f'<div class="sol-toast sol-x" data-s="4"><span class="sol-toast-ic">{ic("dl")}</span><span class="sol-toast-b"><b><span class="sol-sw"><span class="sol-xo" data-e="5">{ex[0]}</span>'
           f'<span class="sol-x" data-s="5">{ex[1]}</span></span></b><span>{ex[2]}</span>{bar}</span></div>')
    main = f'<div class="sol-main sol-m-vid">{tb}<div class="sol-vb">{pv}{side}{tl}</div></div>'
    body = app(d['crumbs'], 'video', main) + tst
    return scene('vid', '600 1300 2600 3300 5300', body)


# ================================================================== treść scen
STAGE = {}
STAGE['chat'] = dict(
    crumbs=['Asystent AI', 'Skrzynka'], inbox='Rozmowy', inbox_n='AI: 3',
    new=('Marta K.', 'MK', 'Strona', 'Szukam roweru elektrycznego do miasta…', 'teraz'),
    old=[('Piotr W.', 'PW', 'WhatsApp', 'Dziękuję, rower dotarł.', '12:40'), ('Ewa S.', 'ES', 'Telegram', 'Czy jest rama 54 cm?', '11:05')],
    chan='Czat na stronie', ai='AI odpowiada',
    q='Szukam roweru elektrycznego do miasta. Coś do 6 tys. zł?',
    a1='Polecam ten model:', card=('prod', 'E-City 2', 'Rower miejski · 5&nbsp;790 zł', 'Do koszyka'),
    a2='Umówić jazdę próbną?', chips=['Sob 10:00', 'Sob 12:00'], pick=1,
    sys='Rezerwacja potwierdzona · sob 12:00', cmp='Napisz wiadomość…',
    pn_sub='Klient z czatu na stronie', st_l='Status', status=('Nowy', 'Umówiony'),
    fields=[('Budżet', 'do 6&nbsp;000 zł', 2, '60%'), ('Produkt', 'E-City 2', 4, '50%'), ('Jazda próbna', 'sob 12:00', 8, '58%')],
    toast=('check', 'Zapisano w CRM', 'Kontakt i termin jazdy próbnej'))

STAGE['flow'] = dict(
    crumbs=['Automatyzacje', 'Scenariusze'], name='Zamówienie opłacone → realizacja', ok='Sukces · 1,2 s',
    nodes=[('card', 'Nowa płatność', 'Przelewy24 · BLIK'), ('shield', 'Weryfikacja', 'kwota i status'), ('box', 'Wysyłka produktu', 'e-mail z plikiem PDF'),
           ('send', 'Powiadomienie', 'Telegram · zespół'), ('sheet', 'Wpis do arkusza', 'Google Sheets')],
    execs=[('#4183', '1,2 s'), ('#4182', '11:42', '1,4 s'), ('#4181', '10:15', '1,1 s'), ('#4180', '09:03', '1,3 s')],
    toast=('send', 'Telegram · teraz', 'Nowe zamówienie opłacone — produkt wysłany.'))

STAGE['doc'] = dict(
    crumbs=['Dokumenty', 'Umowy'], form_t='Nowy dokument',
    sel=('Klient', 'Wybierz klienta', ['Firma ABC sp. z o.o.', 'Firma XYZ S.A.', 'Biuro Projektowe s.c.'], 0),
    form=[('Produkt', 'Szkolenie online dla zespołu', 5, '86%'), ('Ilość', '12 osób', 5, '40%'), ('Kwota', '4&nbsp;680,00 zł', 6, '52%')],
    src=('sync', 'Dane z CRM'), btn=('doc', 'Generuj PDF'),
    title='Umowa sprzedaży', title_s='Umowa sprzedaży', no='nr 2026/12/14',
    rows=[('Klient', 'Firma ABC sp. z o.o.', 4, '64%', 0), ('Produkt', 'Szkolenie online dla zespołu', 5, '82%', 0), ('Ilość', '12 osób', 5, '30%', 0),
          ('Kwota', '<b class="sol-cnt" data-from="0" data-at="6">4&nbsp;680</b>,00 zł', 6, '44%', 0),
          ('Kwota słownie', 'cztery tysiące sześćset osiemdziesiąt złotych 00/100', 6, '92%', 1)],
    sig=('Sprzedający', 'Kupujący'), stamp='PDF gotowy',
    toast=('mail', 'Wysłano do: Firma ABC', 'umowa_2026-12-14.pdf · DOCX i PDF'))

STAGE['crm'] = dict(
    crumbs=['Sprzedaż', 'Lejki'], name='Lejek sprzedaży B2B', filter='Mój zespół', add='Szansa',
    cols=[
        dict(name='Nowy lead', n=(1, 2, 1), sum=('2&nbsp;400', '12&nbsp;200', 1), cards=[
            dict(role='new', t='Strona i czat AI', s='Formularz na stronie', si='web', v='9&nbsp;800 zł', ini='MK', h=1, pill=('Nowy', 'acc')),
            dict(role='push', t='Audyt procesu', s='Polecenie', si='users', v='2&nbsp;400 zł', ini='TW', h=2)]),
        dict(name='Kwalifikacja', n=(2, 1, 5), sum=('24&nbsp;600', '6&nbsp;200', 5), cards=[
            dict(t='Automatyzacja faktur', s='Biuro rachunkowe', si='mail', v='6&nbsp;200 zł', ini='AN', h=3),
            dict(role='drag', t='Wdrożenie CRM', s='Hurtownia', si='link', v='18&nbsp;400 zł', ini='PK', h=1, chip=('Zadanie: jutro 10:00', 6, 'bell'))]),
        dict(name='Oferta', n=(1, 2, 5), sum=('12&nbsp;900', '31&nbsp;300', 5), drop=1, cards=[
            dict(t='Sklep internetowy', s='Branża meblowa', si='cart', v='12&nbsp;900 zł', ini='EZ', h=2)]),
        dict(name='Wygrana', n=(1,), sum=('15&nbsp;600',), cards=[
            dict(t='Panel raportów', s='E-commerce', si='chart', v='15&nbsp;600 zł', ini='JB', h=3, pill=('Wygrana', 'ok'))]),
    ],
    toast=('bell', 'Zadanie dodane automatycznie', 'Wyślij ofertę — jutro 10:00'))

SALES = [1200, 1450, 1100, 1600, 1900, 1700, 2100, 1800, 2300, 2600, 2200, 2500, 2900, 2700, 3100, 3400, 3000, 3300, 3800, 3600, 4100, 3900, 4400, 4700, 4300, 4800, 5200, 5000, 5600, 6240]
STAGE['dash'] = dict(
    crumbs=['Panel firmy', 'Przegląd'], title='Przegląd', range='Ostatnie 30 dni',
    kpis=[('Przychód', '48&nbsp;920', ' zł', '+8,4%'), ('Zamówienia', '312', '', '+5,1%'), ('Średni koszyk', '157', ' zł', '+3,2%'), ('Nowi klienci', '64', '', '−2,0%')],
    chart=dict(t='Sprzedaż dzienna', lg='Przychód', vals=SALES, ymax=7000, ticks=[(0, '0'), (2000, '2 tys.'), (4000, '4 tys.'), (6000, '6 tys.')],
               xl=[(0, '5 lis'), (7, '12 lis'), (14, '19 lis'), (21, '26 lis'), (29, '4 gru')], hover=22, tip=('27 lis', '4&nbsp;400 zł')),
    table=dict(t='Ostatnie zamówienia', more='Wszystkie', cols='3.6em minmax(0,1fr) 6.8em 5.4em', head=['Nr', 'Klient', 'Status', 'Kwota'],
               new=[tdc('#1048', 'sol-mono'), who('AN', 'Anna N.', 1), pill('Opłacone', 'ok'), tdc('289 zł', 'sol-mono sol-r')],
               rows=[[tdc('#1047', 'sol-mono'), who('MK', 'Marek K.', 2), pill('Wysłane'), tdc('1&nbsp;240 zł', 'sol-mono sol-r')],
                     [tdc('#1046', 'sol-mono'), who('EW', 'Ewa W.', 3), pill('Opłacone', 'ok'), tdc('156 zł', 'sol-mono sol-r')],
                     [tdc('#1045', 'sol-mono'), who('TZ', 'Tomasz Z.', 1), pill('W realizacji', 'acc'), tdc('412 zł', 'sol-mono sol-r')]]),
    toast=('bell', 'Alert: zapas poniżej minimum', 'Filtry do wody — zostały 4 sztuki'))

STAGE['web'] = dict(
    crumbs=['Strony', 'twojafirma.pl'], url='twojafirma.pl', ly_t='Sekcje', tap=2,
    layers=[('list', 'Nawigacja'), ('image', 'Hero'), ('kanban', 'Usługi'), ('mail', 'Kontakt')],
    page=dict(brand='Twoja Firma', links=['Usługi', 'Cennik', 'O nas'], nav_btn='Kontakt', kick='Nowoczesne usługi', h='Strona, która sprzedaje',
              p='Jasna oferta, szybkie ładowanie i kontakt jednym kliknięciem.', cta='Zamów wycenę',
              sec=('cards', 'Usługi', [('tool', 'Montaż', 'Szybko i czysto'), ('shield', 'Serwis', 'Z gwarancją'), ('chat', 'Doradztwo', 'Bez zobowiązań')])),
    end=('rings', 'PageSpeed', [('Wydajność', '100'), ('SEO', '100'), ('Dostępność', '100')]),
    toast=('globe', 'Strona opublikowana', 'twojafirma.pl · certyfikat SSL aktywny'))

STAGE['vid'] = dict(
    kind='film', crumbs=['Treści', 'Projekty wideo'], name='Prezentacja produktu', seg=['16:9', '9:16', '1:1'], pick=1,
    words='Twój produkt w 30 sekund, bez kamery i studia', rec='Lektor AI', tc='00:12 / 00:30',
    side_t='Ustawienia', props=[('Lektor', 'mic', 'Polski, ciepły głos'), ('Napisy', 'cc', 'Słowo po słowie'), ('Muzyka', 'play', 'Spokojna, w tle')],
    ruler=['0:00', '0:05', '0:10', '0:15', '0:20', '0:25', '0:30'], clips=[(22, 'Intro'), (30, 'Produkt'), (18, 'Detale'), (26, 'Kontakt')],
    export=('Eksport MP4 · 9:16', 'Gotowe: rolka 9:16', '1080 × 1920 · napisy wtopione'))


# ================================================================== okna szczegółów
def win(slug, tab, h, lead, demo, steps, gains, example, tags, price, more=None, nocennik=False):
    pr = f'<span class="dt-price">od <b>{price}</b> netto</span>' if price else '<span class="dt-price">Wycena po krótkiej rozmowie</span>'
    mo = ('<div class="dt-grid">' + ''.join(f'<div class="dt-card"><h4 class="dt-k">{t}</h4><ul class="dt-list">{"".join("<li>" + x + "</li>" for x in L)}</ul></div>' for t, L in more) + '</div>\n') if more else ''
    cen = '' if nocennik else '<a class="btn btn-line" href="pricing/">Zobacz cennik</a>'
    return (f'<template id="dt-sol-{slug}">\n <span class="dt-crumb-src" hidden>Rozwiązania · {tab}</span>\n'
            f' <h2 class="dt-h">{h}</h2>\n <p class="dt-lead">{lead}</p>\n'
            f' <div class="dt-stage"><div class="sol-dtw" aria-hidden="true"><div class="sol-dts">{demo}</div></div></div>\n'
            f' <div class="dt-grid"><div class="dt-card"><h4 class="dt-k">Jak to działa</h4><ol class="dt-steps">{"".join("<li>" + s + "</li>" for s in steps)}</ol></div>'
            f'<div class="dt-card"><h4 class="dt-k">Co zyskujesz</h4><ul class="dt-list">{"".join("<li>" + g + "</li>" for g in gains)}</ul></div></div>\n'
            f' <div class="dt-card sol-dt-ex"><h4 class="dt-k">Przykład wdrożenia</h4><p>{example}</p></div>\n'
            f' {mo}<div class="dt-tags">{"".join("<span>" + t + "</span>" for t in tags)}</div>\n'
            f' <div class="dt-foot">{pr}<div class="sol-dt-cta">{cen}'
            f'<a class="btn btn-blue" href="https://wa.me/48500864204" target="_blank" rel="noopener">Omówmy projekt <span class="arr">→</span></a></div></div>\n</template>')


def W(slug, demo, **k):
    return dict(slug=slug, demo=demo, **k)


T1, T2, T3, T4, T5, T6, T7 = 'Asystenci AI', 'Automatyzacje procesów', 'Dokumenty i finanse', 'CRM i sprzedaż', 'Aplikacje i panele', 'Strony i sklepy', 'Treści i marketing AI'

TABS = []  # (tab id, label, sub, scene html, cards)

# ---------- 1 · asystenci
c1 = [
    dict(slug='sprzedaz', icon='<path d="M4 5.5h16v10H9l-5 4z"/><path d="M8.5 10.5h7"/>', t='Asystent sprzedaży',
         p='Na stronie, w Telegramie, WhatsAppie i na Instagramie. Odpowiada na pytania, dobiera ofertę, zbiera kontakt i umawia termin.',
         ex='bot sklepu, który pomaga wybrać produkt i przyjmuje zamówienie.',
         h='Asystent <em>sprzedaży</em>',
         lead='Asystent AI rozmawia z klientami na stronie, w Telegramie, WhatsAppie i na Instagramie. Zna Twoją ofertę, dobiera produkt do potrzeb i budżetu, zbiera kontakt i umawia termin. Każda rozmowa trafia do CRM razem z historią.',
         steps=['Zbieramy ofertę, cennik, najczęstsze pytania i zasady sprzedaży.', 'Projektujemy scenariusze rozmów i ton zgodny z Twoją marką.',
                'Podłączamy asystenta do wybranych kanałów oraz do CRM lub kalendarza.', 'Testujemy na prawdziwych pytaniach, uruchamiamy i poprawiamy po starcie.'],
         gains=['Odpowiedź w kilka sekund — także wieczorem i w weekend.', 'Klient dostaje konkretną propozycję zamiast linku do katalogu.',
                'Kontakty i terminy zapisują się same, bez przepisywania.', 'Trudniejsze rozmowy przejmuje człowiek, z pełną historią.'],
         example='Sklep z ekspresami do kawy: asystent na WhatsAppie pyta o liczbę osób w biurze i budżet, proponuje pasujący model z katalogu i przyjmuje zamówienie. Dane klienta i zamówienie trafiają do CRM, a zespół dostaje powiadomienie.',
         tags=['WhatsApp', 'Telegram', 'Instagram', 'OpenAI', 'Claude', 'HubSpot'], price='1&nbsp;990 zł',
         demo=chat(dict(crumbs=['Asystent AI', 'Skrzynka'], inbox='Rozmowy', inbox_n='AI: 5',
                        new=('Karolina M.', 'KM', 'WhatsApp', 'Potrzebuję ekspresu do biura…', 'teraz'),
                        old=[('Tomasz R.', 'TR', 'Strona', 'Dziękuję, wszystko jasne.', '10:24'), ('Ola P.', 'OP', 'Instagram', 'Czy macie młynki ręczne?', '9:51')],
                        chan='WhatsApp', ai='AI odpowiada', q='Potrzebuję ekspresu do biura na 10 osób. Budżet do 2 500 zł.',
                        a1='Do takiego biura polecam:', card=('prod', 'Ekspres Office Pro', 'Do 15 osób · 2&nbsp;390 zł', 'Do koszyka'),
                        a2='Dostawa jutro czy w piątek?', chips=['Jutro', 'Piątek'], pick=0, sys='Zamówienie przyjęte · dostawa jutro', cmp='Napisz wiadomość…',
                        pn_sub='Klient z WhatsAppa', st_l='Status', status=('Nowy', 'Zamówienie'),
                        fields=[('Budżet', 'do 2&nbsp;500 zł', 2, '60%'), ('Produkt', 'Ekspres Office Pro', 4, '80%'), ('Dostawa', 'jutro', 8, '40%')],
                        toast=('check', 'Zapisano w CRM', 'Kontakt, zamówienie i historia rozmowy')))),
    dict(slug='obsluga', icon='<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="13" width="4" height="6" rx="1.5"/><rect x="17" y="13" width="4" height="6" rx="1.5"/>', t='Obsługa klienta 24/7',
         p='Odpowiada na podstawie Twojej bazy wiedzy, rozumie zdjęcia i zrzuty ekranu, a trudne sprawy przekazuje człowiekowi.',
         ex='klient wysyła zrzut błędu, asystent rozpoznaje problem i odsyła instrukcję.',
         h='Obsługa klienta <em>24/7</em>',
         lead='Asystent odpowiada klientom na podstawie Twojej bazy wiedzy: instrukcji, regulaminów i typowych zgłoszeń. Rozumie zdjęcia i zrzuty ekranu. Gdy sprawa wymaga decyzji człowieka, przekazuje ją zespołowi z pełnym kontekstem.',
         steps=['Porządkujemy bazę wiedzy: instrukcje, FAQ, regulaminy i typowe zgłoszenia.', 'Ustalamy, na co asystent odpowiada sam, a co przekazuje zespołowi.',
                'Łączymy go z kanałami kontaktu i systemem zgłoszeń lub CRM.', 'Sprawdzamy odpowiedzi na prawdziwych pytaniach i uzupełniamy wiedzę po starcie.'],
         gains=['Klienci dostają pomoc o każdej porze, bez kolejki.', 'Odpowiedzi są spójne i oparte na Twoich dokumentach.',
                'Zespół zajmuje się tylko sprawami, które wymagają człowieka.', 'Każde przekazanie trafia z opisem problemu i historią rozmowy.'],
         example='Firma z aplikacją dla klientów: użytkownik wysyła zrzut ekranu z błędem logowania. Asystent rozpoznaje komunikat i odsyła instrukcję z bazy wiedzy, a gdy problem nie znika — zakłada zgłoszenie i przekazuje je konsultantowi.',
         tags=['Claude', 'OpenAI', 'Notion', 'Telegram', 'WhatsApp', 'HubSpot'], price='3&nbsp;990 zł',
         demo=chat(dict(crumbs=['Wsparcie', 'Zgłoszenia'], inbox='Zgłoszenia', inbox_n='AI: 8',
                        new=('Jan B.', 'JB', 'Strona', 'Po aktualizacji widzę błąd 403', 'teraz'),
                        old=[('Anna Z.', 'AZ', 'E-mail', 'Jak zmienić dane do faktury?', '8:12'), ('Marek L.', 'ML', 'Telegram', 'Dziękuję, działa.', '7:40')],
                        chan='Czat na stronie', ai='AI odpowiada', q='Po aktualizacji aplikacja pokazuje błąd 403.', att='zrzut_ekranu.png',
                        a1='Na zrzucie widzę wygasłą sesję. Zrób tak:', card=('steps', 'Wyloguj się z aplikacji', 'Zaloguj się ponownie'),
                        a2='Czy to rozwiązało problem?', chips=['Tak', 'Nie, połącz z zespołem'], pick=1, sys='Przekazano do zespołu · zgłoszenie #2041', cmp='Napisz wiadomość…',
                        pn_sub='Zgłoszenie z czatu', st_l='Status', status=('Otwarte', 'U konsultanta'),
                        fields=[('Temat', 'Błąd 403 po aktualizacji', 2, '84%'), ('Rozpoznanie AI', 'Wygasła sesja', 4, '60%'), ('Przypisano', 'Zespół wsparcia', 8, '70%')],
                        toast=('bell', 'Zgłoszenie utworzone', 'Z opisem, zrzutem ekranu i historią rozmowy')))),
    dict(slug='wewnetrzny', icon='<path d="M5 4.5h10l4 4V20H5z"/><circle cx="11" cy="13" r="3"/><path d="m13.2 15.2 2.3 2.3"/>', t='Asystent wewnętrzny',
         p='Wdrażanie nowych pracowników, helpdesk i wyszukiwanie w dokumentach oraz procedurach firmy.',
         ex='„Jak wystawić korektę faktury?” — odpowiedź z wewnętrznej instrukcji w 5 sekund.',
         h='Asystent <em>wewnętrzny</em>',
         lead='Asystent dla Twojego zespołu, który zna procedury, instrukcje i dokumenty firmy. Pomaga we wdrożeniu nowych osób, odpowiada na pytania helpdesku i zawsze podaje źródło odpowiedzi. Dostęp do dokumentów ustawiamy według ról.',
         steps=['Wybieramy źródła: procedury, instrukcje, regulaminy i bazę wiedzy zespołu.', 'Ustawiamy dostępy, aby każdy widział tylko dokumenty swojego działu.',
                'Podłączamy asystenta tam, gdzie pracuje zespół: w Telegramie, w przeglądarce lub w panelu firmy.', 'Testujemy na pytaniach zespołu i aktualizujemy wiedzę razem z dokumentami.'],
         gains=['Nowe osoby szybciej odnajdują się w firmie.', 'Mniej powtarzających się pytań do kierowników i księgowości.',
                'Każda odpowiedź ma link do dokumentu źródłowego.', 'Wiedza firmy jest w jednym miejscu, a nie w głowach kilku osób.'],
         example='Biuro rachunkowe: nowa osoba w zespole pyta, jak wystawić korektę faktury. Asystent odpowiada krok po kroku na podstawie wewnętrznej instrukcji, podaje nazwę dokumentu i na prośbę wysyła wzór korekty.',
         tags=['Claude', 'OpenAI', 'Notion', 'Dysk Google', 'Telegram', 'Supabase'], price='5&nbsp;190 zł',
         demo=chat(dict(crumbs=['Zespół', 'Asystent firmy'], inbox='Pytania zespołu', inbox_n='AI: 4',
                        new=('Natalia W.', 'NW', 'Księgowość', 'Jak wystawić korektę faktury?', 'teraz'),
                        old=[('Kamil D.', 'KD', 'Sprzedaż', 'Gdzie jest wzór umowy?', '9:30'), ('Iza R.', 'IR', 'Biuro', 'Jasne, dziękuję.', '8:55')],
                        chan='Panel zespołu', ai='AI odpowiada', q='Jak wystawić korektę faktury?',
                        a1='Według instrukcji „Faktury — korekty”:', card=('doc', 'Procedura_korekty.pdf', 'Księgowość · str. 3', 'Otwórz'),
                        a2='Wysłać Ci wzór korekty?', chips=['Tak, wyślij', 'Nie'], pick=0, sys='Wzór wysłany na Twoją skrzynkę', cmp='Zadaj pytanie…',
                        pn_sub='Dział księgowości', st_l='Pytanie', status=('Otwarte', 'Rozwiązane'),
                        fields=[('Rola', 'Nowy pracownik', 2, '64%'), ('Źródło', 'Procedura_korekty.pdf', 4, '88%'), ('Wysłano', 'Wzór korekty', 8, '60%')],
                        toast=('doc', 'Odpowiedź ze źródłem', 'Link do instrukcji zapisany w historii')))),
]
TABS.append(('1', 'Asystenci AI', 'Boty AI na czacie, w dokumentach i zadaniach', chat(STAGE['chat']), c1, T1, ''))

# ---------- 2 · automatyzacje
c2 = [
    dict(slug='zamowienia', icon='<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M3 10h18M7 15h4"/>', t='Zamówienia i płatności',
         p='Po opłaceniu system sam wydaje produkt, wysyła dokumenty i powiadamia zespół.', ex='sklep, który realizuje zamówienia także w nocy i w weekendy.',
         h='Zamówienia <em>i płatności</em>',
         lead='Po opłaceniu zamówienia system sam sprawdza płatność, wydaje produkt, wysyła dokumenty i powiadamia zespół. Działa o każdej porze, także w nocy i w weekendy, a każde wykonanie zostaje zapisane w historii.',
         steps=['Rozpisujemy obecny proces: od płatności do wysyłki i księgowania.', 'Budujemy scenariusz w n8n lub Make z obsługą błędów i ponowień.',
                'Łączymy płatności, sklep, pocztę, arkusze i komunikator zespołu.', 'Testujemy na prawdziwych zamówieniach, uruchamiamy i monitorujemy.'],
         gains=['Klient dostaje produkt i dokumenty od razu po płatności.', 'Zespół nie przepisuje danych między systemami.',
                'Każde zamówienie zostawia ślad w historii wykonań.', 'Błędy płatności trafiają do Ciebie jako powiadomienie.'],
         example='Sklep z produktami cyfrowymi: po płatności BLIK system weryfikuje kwotę i status, wysyła klientowi e-mail z plikiem PDF, dopisuje zamówienie do arkusza i powiadamia zespół w Telegramie.',
         tags=['Przelewy24', 'Stripe', 'WooCommerce', 'n8n', 'Make', 'Google Sheets', 'Telegram'], price='3&nbsp;990 zł',
         demo=flow(dict(crumbs=['Automatyzacje', 'Scenariusze'], name='Płatność kartą → faktura', ok='Sukces · 1,6 s',
                        nodes=[('card', 'Płatność przyjęta', 'Stripe · karta'), ('shield', 'Weryfikacja', 'kwota i status'), ('doc', 'Faktura', 'PDF z szablonu'),
                               ('mail', 'E-mail do klienta', 'Gmail'), ('send', 'Powiadomienie', 'Telegram · zespół')],
                        execs=[('#2210', '1,6 s'), ('#2209', '22:14', '1,5 s'), ('#2208', '19:02', '1,7 s'), ('#2207', '16:48', '1,4 s')],
                        toast=('mail', 'Faktura wysłana', 'Klient dostał PDF, zespół — powiadomienie.')))),
    dict(slug='poczta', icon='<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/>', t='Poczta i zgłoszenia',
         p='AI czyta wiadomości, nadaje im kategorię, przygotowuje odpowiedź i zakłada zadanie.', ex='zapytania ofertowe od razu trafiają do właściwej osoby.',
         h='Poczta <em>i zgłoszenia</em>',
         lead='AI czyta przychodzące wiadomości, rozpoznaje temat i pilność, przygotowuje szkic odpowiedzi i zakłada zadanie dla właściwej osoby. Ty tylko zatwierdzasz odpowiedź albo ją poprawiasz.',
         steps=['Ustalamy kategorie wiadomości i zasady przydziału do osób.', 'Uczymy AI rozpoznawać tematy na przykładach z Twojej skrzynki.',
                'Łączymy pocztę z CRM, listą zadań i komunikatorem zespołu.', 'Startujemy z ręcznym zatwierdzaniem odpowiedzi, potem rozszerzamy automatyzację.'],
         gains=['Zapytania ofertowe od razu trafiają do właściwej osoby.', 'Szkic odpowiedzi czeka gotowy do wysłania.',
                'Nic nie ginie w skrzynce — każda sprawa ma zadanie i termin.', 'Pilne wiadomości wyróżnia osobne powiadomienie.'],
         example='Firma usługowa z jedną wspólną skrzynką: zapytanie ofertowe dostaje kategorię „Oferta”, trafia do handlowca jako zadanie w CRM, a w skrzynce czeka szkic odpowiedzi z pytaniami o szczegóły.',
         tags=['Gmail', 'OpenAI', 'Claude', 'n8n', 'HubSpot', 'Telegram'], price='2&nbsp;890 zł',
         demo=flow(dict(crumbs=['Automatyzacje', 'Scenariusze'], name='Nowa wiadomość → zadanie', ok='Sukces · 2,4 s',
                        nodes=[('mail', 'Nowa wiadomość', 'Gmail · skrzynka biura'), ('spark', 'Klasyfikacja AI', 'temat i pilność'), ('doc', 'Szkic odpowiedzi', 'Claude'),
                               ('users', 'Zadanie w CRM', 'HubSpot'), ('send', 'Powiadomienie', 'Telegram · handlowiec')],
                        execs=[('#8812', '2,4 s'), ('#8811', '09:41', '2,1 s'), ('#8810', '09:27', '2,6 s'), ('#8809', '08:55', '2,2 s')],
                        toast=('users', 'Nowe zadanie: Oferta', 'Szkic odpowiedzi czeka w skrzynce.')))),
    dict(slug='synchronizacja', icon='<path d="M20 12a8 8 0 0 1-14 5.3M4 12a8 8 0 0 1 14-5.3"/><path d="M18 3v4h-4M6 21v-4h4"/>', t='Synchronizacja danych',
         p='Sklep, arkusze, CRM i księgowość zawsze mają te same, aktualne dane.', ex='nowe zamówienie pojawia się w arkuszu i w CRM bez przepisywania.',
         h='Synchronizacja <em>danych</em>',
         lead='Sklep, arkusze, CRM i księgowość pracują na tych samych, aktualnych danych. Zmiana w jednym miejscu sama trafia do pozostałych systemów — bez ręcznego przepisywania i bez rozbieżności.',
         steps=['Mapujemy, gdzie powstają dane i które systemy ich potrzebują.', 'Ustalamy pola, formaty i zasady rozwiązywania konfliktów.',
                'Budujemy połączenia przez API, webhooki albo w n8n lub Make.', 'Uruchamiamy z dziennikiem zmian i alertem w razie błędu.'],
         gains=['Jedno źródło prawdy zamiast kilku wersji tych samych danych.', 'Koniec z kopiowaniem zamówień i kontaktów między systemami.',
                'Raporty liczą się na aktualnych danych.', 'Każda zmiana jest zapisana i łatwa do sprawdzenia.'],
         example='Sklep na WooCommerce: nowe zamówienie trafia do arkusza Google z podziałem na produkty, a dane klienta zapisują się w CRM jako kontakt. Zmiana statusu w sklepie aktualizuje oba miejsca.',
         tags=['WooCommerce', 'Shopify', 'Google Sheets', 'HubSpot', 'Pipedrive', 'n8n', 'Make'], price='1&nbsp;090 zł',
         demo=flow(dict(crumbs=['Automatyzacje', 'Scenariusze'], name='Sklep → arkusz i CRM', ok='Sukces · 0,9 s',
                        nodes=[('cart', 'Nowe zamówienie', 'WooCommerce · webhook'), ('sync', 'Mapowanie pól', 'produkt, klient, kwota'), ('sheet', 'Nowy wiersz', 'Google Sheets'),
                               ('users', 'Kontakt i transakcja', 'HubSpot'), ('doc', 'Dokument sprzedaży', 'księgowość')],
                        execs=[('#5530', '0,9 s'), ('#5529', '13:20', '0,8 s'), ('#5528', '12:57', '1,0 s'), ('#5527', '12:31', '0,9 s')],
                        toast=('sync', 'Dane zsynchronizowane', 'Arkusz, CRM i księgowość — ta sama wersja.')))),
]
TABS.append(('2', 'Automatyzacje procesów', 'Procesy, które dzieją się same', flow(STAGE['flow']), c2, T2, ''))

# ---------- 3 · dokumenty
c3 = [
    dict(slug='umowy', icon='<path d="M6 3.5h8l4 4v13H6z"/><path d="M14 3.5v4h4M9 12h6M9 16h4"/>', t='Umowy i oferty z szablonu',
         p='Wybierasz klienta i produkt, a system składa gotowy dokument DOCX i PDF.', ex='umowa sprzedaży z kwotą słownie i danymi firmy w kilka sekund.',
         h='Umowy i oferty <em>z szablonu</em>',
         lead='Wybierasz klienta i produkt, a system składa gotowy dokument z Twojego szablonu: dane obu stron, ceny, kwotę słownie i numer. Dostajesz plik DOCX do edycji i PDF do wysłania.',
         steps=['Przenosimy Twoje wzory umów i ofert do szablonów z polami.', 'Podłączamy źródło danych: CRM, arkusz albo formularz.',
                'Ustalamy numerację, nazwy plików i miejsce zapisu.', 'Dodajemy wysyłkę e-mailem i kopię w archiwum.'],
         gains=['Dokument gotowy w kilka sekund, bez kopiowania danych.', 'Bez literówek w danych klienta i kwotach.',
                'Spójny wygląd wszystkich dokumentów firmy.', 'Każdy plik ma numer i trafia do archiwum.'],
         example='Firma szkoleniowa: handlowiec wybiera klienta z CRM i rodzaj szkolenia, a system tworzy umowę z liczbą uczestników, kwotą słownie i danymi obu stron, zapisuje PDF na Dysku Google i wysyła go klientowi.',
         tags=['Google Docs', 'Dysk Google', 'Gmail', 'HubSpot', 'n8n'], price='2&nbsp;590 zł',
         demo=doc(dict(crumbs=['Dokumenty', 'Oferty'], form_t='Nowa oferta',
                       sel=('Klient', 'Wybierz klienta', ['Firma ABC sp. z o.o.', 'Firma XYZ S.A.', 'Biuro Projektowe s.c.'], 1),
                       form=[('Usługa', 'Wdrożenie systemu CRM', 5, '80%'), ('Termin', 'do 31.01.2027', 5, '54%'), ('Wartość', '18&nbsp;400,00 zł', 6, '56%')],
                       src=('sync', 'Dane z CRM'), btn=('doc', 'Generuj PDF'),
                       title='Oferta handlowa', title_s='Oferta handlowa', no='OF/2026/12/07',
                       rows=[('Klient', 'Firma XYZ S.A.', 4, '52%', 0), ('Usługa', 'Wdrożenie systemu CRM', 5, '76%', 0), ('Termin realizacji', 'do 31.01.2027', 5, '46%', 0),
                             ('Wartość netto', '<b class="sol-cnt" data-from="0" data-at="6">18&nbsp;400</b>,00 zł', 6, '44%', 0),
                             ('Słownie', 'osiemnaście tysięcy czterysta złotych 00/100', 6, '90%', 1)],
                       sig=('Przygotował', 'Akceptacja'), stamp='PDF gotowy',
                       toast=('mail', 'Wysłano do: Firma XYZ', 'oferta_OF-2026-12-07.pdf')))),
    dict(slug='faktury', icon='<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20.5h4"/>', t='Faktury i przypomnienia',
         p='Wystawianie, wysyłka i przypomnienia o płatności — bez pilnowania terminów.', ex='klient dostaje przypomnienie 3 dni przed terminem.',
         h='Faktury <em>i przypomnienia</em>',
         lead='System wystawia faktury, wysyła je klientom i pilnuje terminów płatności. Przed terminem klient dostaje uprzejme przypomnienie, a po wpłacie status faktury zmienia się sam.',
         steps=['Łączymy sprzedaż z programem do faktur lub generatorem z szablonu.', 'Ustalamy harmonogram przypomnień i ich treść.',
                'Podłączamy płatności online lub wyciągi, aby rozpoznawać wpłaty.', 'Dodajemy zestawienie należności i powiadomienia dla Ciebie.'],
         gains=['Faktury wychodzą od razu po sprzedaży.', 'Przypomnienia o płatności wysyłają się same.',
                'Widzisz, kto zapłacił, a kto zalega, w jednym zestawieniu.', 'Mniej niezręcznych telefonów w sprawie płatności.'],
         example='Firma usługowa z abonamentami: na początku miesiąca system wystawia faktury i wysyła je e-mailem, 3 dni przed terminem przypomina o płatności, a po wpłacie oznacza fakturę jako opłaconą w arkuszu.',
         tags=['Gmail', 'Google Sheets', 'Stripe', 'Przelewy24', 'n8n', 'Make'], price='2&nbsp;590 zł',
         demo=doc(dict(crumbs=['Finanse', 'Faktury'], form_t='Nowa faktura',
                       sel=('Nabywca', 'Wybierz nabywcę', ['Firma ABC sp. z o.o.', 'Firma XYZ S.A.', 'Biuro Projektowe s.c.'], 0),
                       form=[('Pozycja', 'Abonament serwisowy — grudzień', 5, '86%'), ('Termin płatności', '18.12.2026', 5, '50%'), ('Kwota brutto', '1&nbsp;845,00 zł', 6, '50%')],
                       src=('bell', 'Przypomnienie: 3 dni przed terminem'), btn=('send', 'Wystaw i wyślij'),
                       title='Faktura VAT', title_s='Faktura VAT', no='FV 2026/12/031',
                       rows=[('Nabywca', 'Firma ABC sp. z o.o.', 4, '60%', 0), ('Pozycja', 'Abonament serwisowy — grudzień', 5, '84%', 0), ('Termin płatności', '18.12.2026', 5, '40%', 0),
                             ('Do zapłaty', '<b class="sol-cnt" data-from="0" data-at="6">1&nbsp;845</b>,00 zł', 6, '42%', 0),
                             ('Słownie', 'jeden tysiąc osiemset czterdzieści pięć złotych 00/100', 6, '92%', 1)],
                       sig=('Wystawił', 'Odebrał'), stamp='Wysłano',
                       toast=('bell', 'Przypomnienie zaplanowane', '15.12.2026 — 3 dni przed terminem')))),
    dict(slug='odczyt', icon='<path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16"/><path d="M8 10h8M8 14h5"/>', t='Odczyt danych z dokumentów',
         p='AI odczytuje paragony, faktury i skany, a potem uzupełnia arkusz.', ex='zdjęcie paragonu staje się pozycją w zestawieniu kosztów.',
         h='Odczyt danych <em>z dokumentów</em>',
         lead='AI odczytuje paragony, faktury i skany — także zdjęcia z telefonu — i zamienia je na uporządkowane dane. Daty, kwoty, NIP i pozycje trafiają do arkusza lub systemu, a Ty tylko zatwierdzasz wynik.',
         steps=['Ustalamy, jakie dokumenty przychodzą i jakie dane z nich potrzebujesz.', 'Konfigurujemy odczyt AI oraz sprawdzanie kwot i numerów NIP.',
                'Wybieramy wejście: e-mail, folder na Dysku albo zdjęcie w Telegramie.', 'Dane trafiają do arkusza lub systemu, a wątpliwe pozycje — do akceptacji.'],
         gains=['Koniec z ręcznym przepisywaniem paragonów i faktur.', 'Zestawienie kosztów aktualne na bieżąco, a nie raz w miesiącu.',
                'Wątpliwe dokumenty są oznaczone do sprawdzenia.', 'Oryginał zostaje podpięty do każdej pozycji.'],
         example='Firma z samochodami służbowymi: kierowca wysyła zdjęcie paragonu za paliwo w Telegramie, AI odczytuje datę, kwotę i NIP stacji, a pozycja pojawia się w arkuszu kosztów z linkiem do zdjęcia.',
         tags=['OpenAI', 'Claude', 'Telegram', 'Google Sheets', 'Dysk Google', 'n8n'], price='5&nbsp;190 zł',
         demo=doc(dict(crumbs=['Finanse', 'Koszty'], form_t='Odczyt dokumentu', ai=1, kind='rcpt',
                       sel=('Plik', 'Wybierz plik', ['paragon_paliwo.jpg', 'faktura_hosting.pdf', 'skan_umowy.pdf'], 0),
                       form=[('Data', '02.12.2026', 5, '46%'), ('NIP sprzedawcy', '123-456-78-90', 5, '62%'), ('Kwota brutto', '312,40 zł', 6, '44%')],
                       src=('scan', 'Odczytano automatycznie'), btn=('sheet', 'Dodaj do arkusza'),
                       title='PARAGON FISKALNY', title_s='paragon_paliwo.jpg',
                       lines=[('Stacja paliw', '', 0, 0), ('NIP 123-456-78-90', '', 5, 0), ('02.12.2026', '14:32', 5, 0), ('Olej napędowy', '312,40', 0, 0), ('SUMA PLN', '312,40', 6, 1)],
                       stamp='Zatwierdzono',
                       toast=('sheet', 'Dodano do arkusza', 'Koszty 2026 · wiersz z linkiem do zdjęcia')))),
    dict(slug='archiwum', icon='<rect x="3" y="4" width="18" height="5" rx="1.5"/><path d="M5 9v10.5h14V9M10 13h4"/>', t='Archiwum dokumentów',
         p='Załączniki z poczty same układają się według lat i tematów.', ex='setki plików z dwóch skrzynek w jednej bazie z wyszukiwarką.',
         h='Archiwum <em>dokumentów</em>',
         lead='Załączniki z poczty same trafiają do archiwum i układają się według lat, tematów i kontrahentów. Każdy plik dostaje opis i tagi, więc znajdziesz go w kilka sekund — nawet po latach.',
         steps=['Wybieramy skrzynki i rodzaje załączników do archiwizacji.', 'Ustalamy strukturę: lata, tematy i kontrahenci.',
                'AI opisuje każdy plik i nadaje mu tagi.', 'Archiwum trafia do bazy z wyszukiwarką, np. w Notion lub na Dysku Google.'],
         gains=['Dokumenty z kilku skrzynek w jednym, uporządkowanym miejscu.', 'Wyszukiwanie po treści, kontrahencie i dacie.',
                'Nowe załączniki archiwizują się na bieżąco.', 'Łatwiejsze przygotowanie dokumentów dla księgowości lub kontroli.'],
         example='Firma z dwiema skrzynkami pocztowymi: setki załączników z kilku lat trafiły do jednej bazy w Notion, podzielonej na lata i tematy. Nowe faktury i umowy dopisują się same, z opisem i linkiem do wiadomości.',
         tags=['Gmail', 'Notion', 'Dysk Google', 'OpenAI', 'n8n'], price='2&nbsp;390 zł',
         demo=doc(dict(crumbs=['Dokumenty', 'Archiwum'], form_t='Nowy załącznik', ai=1,
                       sel=('Folder', 'Wybierz folder', ['2026 / Faktury', '2026 / Umowy', '2026 / Oferty'], 0),
                       form=[('Od', 'Gmail · skrzynka biura', 5, '76%'), ('Kontrahent', 'Firma XYZ S.A.', 5, '56%'), ('Opis', 'Faktura za listopad', 6, '66%')],
                       src=('spark', 'Opis i tagi nadane przez AI'), btn=('folder', 'Zapisz w archiwum'),
                       title='Faktura VAT', title_s='FV_11_2026.pdf', no='FV 11/2026',
                       tags=[('2026', 5), ('Faktury', 5), ('Firma XYZ', 6)],
                       rows=[('Sprzedawca', 'Firma XYZ S.A.', 4, '52%', 0), ('Data wystawienia', '28.11.2026', 5, '40%', 0), ('Do zapłaty', '2&nbsp;460,00 zł', 6, '40%', 0),
                             ('Załącznik z', 'Gmail · 28.11.2026, 9:14', 6, '70%', 0)],
                       sig=('', ''), stamp='W archiwum',
                       toast=('folder', 'Zapisano w archiwum', 'Archiwum / 2026 / Faktury')))),
]
TABS.append(('3', 'Dokumenty i finanse', 'Umowy, faktury i raporty bez ręcznej pracy', doc(STAGE['doc']), c3, T3, ' sol-c4'))

# ---------- 4 · CRM
c4 = [
    dict(slug='crm', icon='<path d="M3.5 5h17l-6.5 8v6l-4-2v-4z"/>', t='Wdrożenie CRM pod Twój proces',
         p='Lejki, pola i role ustawione tak, jak naprawdę sprzedajesz.', ex='lejek sprzedaży B2B z etapami i terminami.',
         h='Wdrożenie CRM <em>pod Twój proces</em>',
         lead='Konfigurujemy CRM tak, jak naprawdę sprzedajesz: etapy lejka, pola, role i uprawnienia. Handlowcy widzą to, czego potrzebują, a Ty masz pełny obraz sprzedaży w jednym miejscu.',
         steps=['Rozpisujemy proces sprzedaży: źródła leadów, etapy i decyzje.', 'Wybieramy CRM albo porządkujemy ten, który już masz.',
                'Ustawiamy lejki, pola, role, uprawnienia i widoki.', 'Przenosimy dane, szkolimy zespół i poprawiamy po pierwszych tygodniach.'],
         gains=['Każda szansa sprzedaży ma etap, wartość i kolejny krok.', 'Zespół pracuje według jednego, wspólnego procesu.',
                'Wartość lejka widzisz bez składania arkuszy.', 'Nowy handlowiec od pierwszego dnia wie, co robić.'],
         example='Firma montażowa: lejek od zapytania przez pomiar i wycenę do realizacji, z wymaganymi polami na każdym etapie i widokiem wartości lejka dla właściciela.',
         tags=['HubSpot', 'Pipedrive', 'Notion', 'Google Sheets'], price='1&nbsp;290 zł',
         demo=kanban(dict(crumbs=['Sprzedaż', 'Lejki'], name='Lejek usług montażowych', filter='Wszyscy', add='Zapytanie',
                          cols=[dict(name='Zapytanie', n=(1, 2, 1), sum=('3&nbsp;200', '7&nbsp;900', 1), cards=[
                                    dict(role='new', t='Klimatyzacja biura', s='Formularz na stronie', si='web', v='4&nbsp;700 zł', ini='DK', h=1, pill=('Nowy', 'acc')),
                                    dict(role='push', t='Pompa ciepła', s='Telefon', si='phone', v='3&nbsp;200 zł', ini='MS', h=2)]),
                                dict(name='Pomiar', n=(2, 1, 5), sum=('14&nbsp;100', '5&nbsp;600', 5), cards=[
                                    dict(t='Rekuperacja domu', s='Polecenie', si='users', v='5&nbsp;600 zł', ini='AW', h=3),
                                    dict(role='drag', t='Ogrzewanie hali', s='Strona', si='web', v='8&nbsp;500 zł', ini='RB', h=1, chip=('Pola wyceny uzupełnione', 6, 'check'))]),
                                dict(name='Wycena', n=(1, 2, 5), sum=('6&nbsp;900', '15&nbsp;400', 5), drop=1, cards=[
                                    dict(t='Serwis instalacji', s='Stały klient', si='tool', v='6&nbsp;900 zł', ini='KP', h=2)]),
                                dict(name='Realizacja', n=(1,), sum=('11&nbsp;300',), cards=[
                                    dict(t='Montaż w biurze', s='Firma', si='box', v='11&nbsp;300 zł', ini='LG', h=3, pill=('W toku', 'acc'))])],
                          toast=('check', 'Etap zmieniony: Wycena', 'Wymagane pola sprawdzone automatycznie')))),
    dict(slug='lejki', icon='<path d="M13 2.5 5 13.5h6.5l-1 8 8.5-11.5H12.5z"/>', t='Automatyczne lejki',
         p='Ocena leadów, przydział, follow-upy i przypomnienia dzieją się same.', ex='lead bez odpowiedzi przez 48 godzin dostaje automatyczny follow-up.',
         h='Automatyczne <em>lejki</em>',
         lead='CRM sam ocenia nowe leady, przydziela je handlowcom, przypomina o kolejnym kroku i wysyła follow-upy. Handlowiec zajmuje się rozmową, a nie pilnowaniem terminów.',
         steps=['Ustalamy kryteria oceny leadów i zasady przydziału.', 'Projektujemy sekwencje follow-upów i przypomnień.',
                'Ustawiamy automatyzacje na zmianę etapu, brak odpowiedzi i termin.', 'Sprawdzamy, które kroki działają, i dostrajamy reguły.'],
         gains=['Żaden lead nie czeka bez odpowiedzi.', 'Najlepiej ocenione leady trafiają na górę listy.',
                'Follow-upy wychodzą na czas, w Twoim stylu.', 'Mniej klikania w CRM, więcej rozmów z klientami.'],
         example='Lead, który nie odpowiedział na ofertę przez 48 godzin, dostaje automatyczny follow-up, a handlowiec — zadanie na telefon następnego dnia. Gdy klient odpowie, sekwencja zatrzymuje się sama.',
         tags=['HubSpot', 'Pipedrive', 'Gmail', 'n8n', 'Make', 'OpenAI'], price='1&nbsp;590 zł',
         demo=kanban(dict(crumbs=['Sprzedaż', 'Lejki'], name='Lejek z automatyzacjami', filter='Mój zespół', add='Lead',
                          cols=[dict(name='Nowy lead', n=(1, 2, 1), sum=('5&nbsp;400', '11&nbsp;900', 1), cards=[
                                    dict(role='new', t='Kampania wiosenna', s='Ocena AI: wysoka', si='spark', v='6&nbsp;500 zł', ini='WN', h=1, pill=('Nowy', 'acc')),
                                    dict(role='push', t='Strona internetowa', s='Ocena AI: średnia', si='spark', v='5&nbsp;400 zł', ini='BK', h=2)]),
                                dict(name='Kontakt', n=(2, 1, 5), sum=('16&nbsp;300', '4&nbsp;100', 5), cards=[
                                    dict(t='Automatyzacja poczty', s='Rozmowa umówiona', si='clock', v='4&nbsp;100 zł', ini='OS', h=3),
                                    dict(role='drag', t='Wdrożenie CRM', s='Po rozmowie', si='chat', v='12&nbsp;200 zł', ini='PK', h=1, chip=('Follow-up za 48 h', 6, 'clock'))]),
                                dict(name='Oferta wysłana', n=(1, 2, 5), sum=('9&nbsp;800', '22&nbsp;000', 5), drop=1, cards=[
                                    dict(t='Czat AI na stronie', s='Follow-up 1 z 2', si='mail', v='9&nbsp;800 zł', ini='JM', h=2)]),
                                dict(name='Wygrana', n=(2,), sum=('21&nbsp;400',), cards=[
                                    dict(t='Panel raportów', s='Umowa podpisana', si='doc', v='15&nbsp;600 zł', ini='EZ', h=3, pill=('Wygrana', 'ok'))])],
                          toast=('clock', 'Sekwencja uruchomiona', 'Brak odpowiedzi przez 48 h → follow-up e-mail')))),
    dict(slug='integracje', icon='<path d="m9 15 6-6"/><path d="m10.5 6.5 1.8-1.8a4 4 0 0 1 5.7 5.7l-1.8 1.8M13.5 17.5l-1.8 1.8a4 4 0 0 1-5.7-5.7l1.8-1.8"/>', t='Integracje',
         p='Formularze, telefony, komunikatory i sklep w jednym miejscu.', ex='zapytanie z formularza od razu staje się szansą sprzedaży w CRM.',
         h='Integracje <em>z CRM</em>',
         lead='Formularze ze strony, telefony, komunikatory i sklep trafiają do jednego CRM. Każde zapytanie od razu staje się kontaktem lub szansą sprzedaży — z informacją, skąd przyszło.',
         steps=['Spisujemy wszystkie kanały, z których przychodzą klienci.', 'Łączymy je z CRM przez API, webhooki lub gotowe integracje.',
                'Ustalamy, jak rozpoznawać duplikaty i oznaczać źródła.', 'Testujemy każdy kanał i dodajemy powiadomienia dla zespołu.'],
         gains=['Wszystkie zapytania w jednym miejscu, bez przeklejania.', 'Wiesz, które kanały przynoszą klientów.',
                'Cała historia kontaktu z klientem w jednej karcie.', 'Szybsza reakcja na każde nowe zapytanie.'],
         example='Zapytanie z formularza na stronie od razu tworzy szansę sprzedaży w CRM ze źródłem „Strona”, wiadomość z WhatsAppa dopisuje się do karty klienta, a zespół dostaje powiadomienie w Telegramie.',
         tags=['WordPress', 'WhatsApp', 'Telegram', 'HubSpot', 'Pipedrive', 'n8n'], price='2&nbsp;590 zł',
         demo=kanban(dict(crumbs=['Sprzedaż', 'Zapytania'], name='Zapytania ze wszystkich kanałów', filter='Źródło: wszystkie', add='Kontakt',
                          cols=[dict(name='Nowe', n=(2, 3, 1), sum=('7&nbsp;300', '10&nbsp;800', 1), cards=[
                                    dict(role='new', t='Wycena strony', s='Formularz na stronie', si='web', v='3&nbsp;500 zł', ini='GZ', h=1, pill=('Strona', 'acc')),
                                    dict(role='push', t='Pytanie o abonament', s='WhatsApp', si='chat', v='2&nbsp;100 zł', ini='HL', h=2)]),
                                dict(name='W kontakcie', n=(2, 1, 5), sum=('10&nbsp;400', '4&nbsp;800', 5), cards=[
                                    dict(t='Sklep z płatnościami', s='Telefon', si='phone', v='4&nbsp;800 zł', ini='CS', h=3),
                                    dict(role='drag', t='Automatyzacja faktur', s='Telegram', si='send', v='5&nbsp;600 zł', ini='UM', h=1, chip=('Historia z 3 kanałów', 6, 'link'))]),
                                dict(name='Oferta', n=(1, 2, 5), sum=('8&nbsp;200', '13&nbsp;800', 5), drop=1, cards=[
                                    dict(t='Asystent AI', s='Instagram', si='image', v='8&nbsp;200 zł', ini='FD', h=2)]),
                                dict(name='Wygrana', n=(1,), sum=('6&nbsp;900',), cards=[
                                    dict(t='Integracja sklepu', s='Formularz na stronie', si='web', v='6&nbsp;900 zł', ini='YB', h=3, pill=('Wygrana', 'ok'))])],
                          toast=('send', 'Telegram · nowe zapytanie', 'Wycena strony — formularz na stronie')))),
]
TABS.append(('4', 'CRM i sprzedaż', 'CRM, który odciąża handlowców', kanban(STAGE['crm']), c4, T4, ''))

# ---------- 5 · aplikacje i panele
RESP = [190, 210, 180, 230, 200, 190, 240, 220, 200, 210, 180, 190, 260, 230, 210, 200, 190, 220, 240, 210, 230, 260, 520, 1500, 2400, 900, 300, 220, 200, 190]
REV = [118, 124, 131, 127, 139, 146, 152, 149, 161, 168, 174, 182]
c5 = [
    dict(slug='aplikacje', icon='<rect x="3" y="4" width="13" height="11" rx="2"/><rect x="14" y="9" width="7" height="11" rx="1.8"/><path d="M3 8h13"/>', t='Aplikacje webowe i PWA',
         p='Działają w przeglądarce i na telefonie, także offline.', ex='aplikacja dla zespołu z planem, materiałami i powiadomieniami push.',
         h='Aplikacje webowe <em>i PWA</em>',
         lead='Budujemy aplikacje szyte na miarę Twojego procesu. Działają w przeglądarce i na telefonie, także offline, i wysyłają powiadomienia push — bez instalowania ze sklepu, wystarczy link.',
         steps=['Analizujemy proces i przygotowujemy klikalny prototyp.', 'Budujemy aplikację w modułach o stałej cenie.',
                'Dodajemy logowanie, role, powiadomienia push i tryb offline.', 'Uruchamiamy, szkolimy zespół i rozwijamy kolejne moduły.'],
         gains=['Jedno narzędzie zamiast kilku arkuszy i czatów.', 'Działa na każdym telefonie i komputerze.',
                'Kod i dostępy zostają u Ciebie.', 'Łatwo dodać kolejne moduły, gdy firma rośnie.'],
         example='Aplikacja dla zespołu z planem tygodnia, materiałami i powiadomieniami push: każdy widzi swoje zadania, a zmiany w planie od razu trafiają na telefony.',
         tags=['PWA', 'Supabase', 'Cloudflare', 'Powiadomienia push'], price='13&nbsp;990 zł',
         demo=dash(dict(crumbs=['Aplikacja zespołu', 'Plan dnia'], title='Plan na dziś', range='Czwartek, 4 grudnia',
                        kpis=[('Zadania dziś', '12', '', ''), ('Ukończone', '7', '', ''), ('Materiały', '34', '', ''), ('Zespół online', '5', '', '')],
                        table=dict(t='Zadania', more='Cały tydzień', cols='3.4em minmax(0,1fr) 7.2em 6.6em', head=['Godz.', 'Zadanie', 'Osoba', 'Status'],
                                   new=[tdc('15:30', 'sol-mono'), tdc('Odbiór materiałów'), who('MK', 'Marek K.', 1), pill('Nowe', 'acc')],
                                   rows=[[tdc('09:00', 'sol-mono'), tdc('Spotkanie zespołu'), who('AN', 'Anna N.', 2), pill('Gotowe', 'ok')],
                                         [tdc('11:00', 'sol-mono'), tdc('Montaż u klienta'), who('PW', 'Piotr W.', 3),
                                          '<span class="sol-sw" data-cur="3" data-tap="4"><span class="sol-xo" data-e="4">' + pill('W toku', 'acc') + '</span><span class="sol-x" data-s="4">' + pill('Gotowe', 'ok') + '</span></span>'],
                                         [tdc('13:00', 'sol-mono'), tdc('Przegląd materiałów'), who('EW', 'Ewa W.', 1), pill('Zaplanowane')]]),
                        toast=('bell', 'Powiadomienie push', 'Nowe zadanie: Odbiór materiałów, 15:30')))),
    dict(slug='panele', icon='<path d="M4 20V4M4 20h16"/><path d="m7.5 15 3.5-4 3 2.5 4.5-6"/>', t='Panele i raporty',
         p='Najważniejsze liczby firmy w jednym miejscu, na żywo.', ex='sprzedaż, zamówienia i koszty z kilku systemów na jednym ekranie.',
         h='Panele <em>i raporty</em>',
         lead='Najważniejsze liczby firmy w jednym miejscu, na żywo: sprzedaż, zamówienia, koszty i zapasy z kilku systemów. Panel odświeża się sam, a raport może codziennie trafiać na Twoją skrzynkę lub do Telegramu.',
         steps=['Ustalamy, jakie decyzje podejmujesz i jakich liczb do nich potrzebujesz.', 'Łączymy źródła: sklep, CRM, arkusze, księgowość i reklamy.',
                'Projektujemy czytelny panel z filtrami i porównaniem okresów.', 'Ustawiamy automatyczne raporty i alerty o odchyleniach.'],
         gains=['Jeden ekran zamiast kilku systemów i arkuszy.', 'Dane aktualne, bez ręcznego składania raportów.',
                'Szybko widzisz, co rośnie, a co wymaga reakcji.', 'Raport przychodzi sam, o stałej porze.'],
         example='Sklep internetowy: sprzedaż, zamówienia i koszty reklam z kilku systemów na jednym ekranie, z porównaniem do poprzedniego miesiąca i codziennym raportem o 8:00 w Telegramie.',
         tags=['Google Sheets', 'Supabase', 'WooCommerce', 'Shopify', 'Telegram'], price='3&nbsp;990 zł',
         demo=dash(dict(crumbs=['Raporty', 'Sprzedaż'], title='Sprzedaż i koszty', range='2026',
                        kpis=[('Przychód', '182', ' tys. zł', '+4,7%'), ('Koszty reklam', '21', ' tys. zł', '+1,2%'), ('Zamówienia', '1&nbsp;164', '', '+6,0%'), ('Zwroty', '18', '', '−0,4%')],
                        chart=dict(t='Przychód miesięczny', lg='tys. zł', vals=REV, ymax=220, ticks=[(0, '0'), (100, '100'), (200, '200')],
                                   xl=[(0, 'sty'), (2, 'mar'), (4, 'maj'), (6, 'lip'), (8, 'wrz'), (11, 'gru')], hover=8, tip=('wrzesień', '161 tys. zł')),
                        table=dict(t='Źródła danych', more='Ustawienia', cols='minmax(0,1fr) 6.4em 5em', head=['Źródło', 'Status', 'Synchr.'],
                                   new=[tdc('Raport dzienny'), pill('Wysłany', 'ok'), tdc('8:00', 'sol-mono sol-r')],
                                   rows=[[tdc('Sklep'), pill('Połączony', 'ok'), tdc('2 min', 'sol-mono sol-r')],
                                         [tdc('Reklamy'), pill('Połączony', 'ok'), tdc('15 min', 'sol-mono sol-r')],
                                         [tdc('Księgowość'), pill('Połączony', 'ok'), tdc('1 h', 'sol-mono sol-r')]]),
                        toast=('send', 'Raport w Telegramie', 'Podsumowanie dnia gotowe o 8:00')))),
    dict(slug='monitoring', icon='<path d="M3 12h4l2.5-6 4 12 2.5-6H21"/>', t='Monitoring i alerty',
         p='System pilnuje procesów i daje znać, gdy coś wymaga reakcji.', ex='codzienny raport i alerty w Telegramie.',
         h='Monitoring <em>i alerty</em>',
         lead='System pilnuje Twoich procesów, stron i integracji. Gdy coś przestaje działać albo liczby odbiegają od normy, od razu dostajesz alert w Telegramie lub e-mailem — zanim zauważą to klienci.',
         steps=['Wybieramy, co ma być pilnowane: strony, płatności, integracje, zapasy.', 'Ustalamy progi i godziny, w których alert ma sens.',
                'Podłączamy powiadomienia do Telegramu, e-maila lub CRM.', 'Dodajemy codzienny raport ze stanem wszystkich procesów.'],
         gains=['O problemie wiesz pierwszy, a nie od klienta.', 'Alerty tylko wtedy, gdy naprawdę trzeba zareagować.',
                'Codzienny raport w jednej wiadomości.', 'Historia zdarzeń ułatwia znalezienie przyczyny.'],
         example='Sklep z integracją płatności i magazynu: system regularnie sprawdza stronę, płatności i stany magazynowe, a gdy zapas spada poniżej minimum, wysyła alert w Telegramie. Codziennie rano przychodzi raport.',
         tags=['Telegram', 'Gmail', 'Cloudflare', 'n8n', 'Google Sheets'], price='1&nbsp;090 zł',
         demo=dash(dict(crumbs=['Monitoring', 'Procesy'], title='Stan procesów', range='Dziś',
                        kpis=[('Procesy aktywne', '14', '', ''), ('Alerty dziś', '1', '', ''), ('Raport dzienny', '8:00', '', ''), ('Sprawdzenia', '288', '', '')],
                        chart=dict(t='Czas odpowiedzi strony', lg='sekundy', vals=RESP, ymax=3000, ticks=[(0, '0'), (1000, '1 s'), (2000, '2 s'), (3000, '3 s')],
                                   xl=[(0, '8:00'), (7, '10:00'), (14, '12:00'), (22, '14:00'), (29, '16:00')], hover=24, tip=('14:37', '2,4 s')),
                        table=dict(t='Procesy', more='Historia', cols='minmax(0,1fr) 7em 4.6em', head=['Proces', 'Status', 'Ostatnio'],
                                   new=[tdc('Alert do zespołu'), pill('Wysłany', 'acc'), tdc('14:37', 'sol-mono sol-r')],
                                   rows=[[tdc('Strona sklepu'), '<span class="sol-sw"><span class="sol-xo" data-e="5">' + pill('Działa', 'ok') + '</span><span class="sol-x" data-s="5">' + pill('Opóźnienie', 'acc') + '</span></span>', tdc('14:37', 'sol-mono sol-r')],
                                         [tdc('Płatności'), pill('Działa', 'ok'), tdc('14:35', 'sol-mono sol-r')],
                                         [tdc('Stany magazynu'), pill('Działa', 'ok'), tdc('14:30', 'sol-mono sol-r')]]),
                        toast=('bell', 'Telegram · alert', 'Strona sklepu odpowiada wolniej niż zwykle')))),
]
TABS.append(('5', 'Aplikacje i panele', 'Aplikacje szyte na miarę Twojej firmy', dash(STAGE['dash']), c5, T5, ''))

# ---------- 6 · strony i sklepy
c6 = [
    dict(slug='strona', icon='<rect x="3" y="4.5" width="18" height="15" rx="2.5"/><path d="M3 9h18M6.5 6.8h.01M9 6.8h.01"/>', t='Strona firmowa',
         p='Nowoczesna i szybka — gotowa nawet w 2 dni robocze.', ex='strona usługowa z cennikiem i kontaktem przez WhatsApp.',
         h='Strona <em>firmowa</em>',
         lead='Nowoczesna, szybka strona, która jasno mówi, czym się zajmujesz, i prowadzi klienta do kontaktu. Projektujemy ją pod Twoją markę, z wersją na telefon i podstawowym SEO. Prosta strona może być gotowa nawet w 2 dni robocze.',
         steps=['Krótka rozmowa o firmie, klientach i celu strony.', 'Projekt i treści: struktura, teksty, zdjęcia i wezwania do działania.',
                'Budowa, wersja na telefon, SEO oraz formularz lub WhatsApp.', 'Publikacja na Twojej domenie i poprawki po przekazaniu.'],
         gains=['Strona szybka na telefonie i komputerze.', 'Jasna oferta i prosty kontakt: telefon, formularz, WhatsApp.',
                'Podstawowe SEO od pierwszego dnia.', 'Domena i dostępy zostają u Ciebie.'],
         example='Firma usługowa: strona z opisem usług, cennikiem, obszarem działania i przyciskiem WhatsApp. Każde zapytanie z formularza trafia na e-mail i do arkusza zgłoszeń.',
         tags=['WordPress', 'Cloudflare', 'Search Console', 'WhatsApp'], price='3&nbsp;990 zł',
         demo=web(dict(crumbs=['Strony', 'twojafirma.pl'], url='twojafirma.pl', ly_t='Sekcje', tap=2,
                       layers=[('list', 'Nawigacja'), ('image', 'Hero'), ('kanban', 'Usługi'), ('mail', 'Kontakt')],
                       page=dict(brand='Twoja Firma', links=['Usługi', 'Cennik', 'Kontakt'], nav_btn='WhatsApp', kick='Remonty i wykończenia', h='Remonty mieszkań pod klucz',
                                 p='Terminy i zakres prac na piśmie, jeden kontakt przez cały remont.', cta='Zamów wycenę',
                                 sec=('cards', 'Usługi', [('tool', 'Malowanie', 'Ściany i sufity'), ('box', 'Podłogi', 'Panele i deski'), ('shield', 'Łazienki', 'Kompleksowo')])),
                       end=('rings', 'PageSpeed', [('Wydajność', '100'), ('SEO', '100'), ('Dostępność', '100')]),
                       toast=('globe', 'Strona opublikowana', 'twojafirma.pl · formularz i WhatsApp aktywne')))),
    dict(slug='sklep', icon='<path d="M5 8h14l-1 12H6z"/><path d="M9 8V6.5a3 3 0 0 1 6 0V8"/>', t='Sklep internetowy',
         p='Katalog, koszyk i płatności BLIK oraz kartą.', ex='sklep z katalogiem produktów i ciemnym motywem.',
         h='Sklep <em>internetowy</em>',
         lead='Sklep z katalogiem, koszykiem i płatnościami BLIK oraz kartą — wygodny na telefonie i prosty w obsłudze dla Ciebie. Zamówienia mogą od razu trafiać do arkusza, CRM i księgowości.',
         steps=['Ustalamy katalog, warianty, dostawy i płatności.', 'Projektujemy sklep pod Twoją markę, zaczynając od wersji na telefon.',
                'Podłączamy płatności, wysyłki i powiadomienia o zamówieniach.', 'Uruchamiamy, uczymy obsługi panelu i poprawiamy po starcie.'],
         gains=['Szybki zakup na telefonie, w kilku krokach.', 'Płatności BLIK i kartą od pierwszego dnia.',
                'Zamówienia i stany magazynowe w jednym panelu.', 'Gotowy do połączenia z automatyzacją zamówień.'],
         example='Sklep z katalogiem produktów i ciemnym motywem: karty produktów z wariantami, koszyk na jednej stronie i płatność BLIK. Po opłaceniu klient dostaje potwierdzenie, a zespół powiadomienie.',
         tags=['WooCommerce', 'Shopify', 'Przelewy24', 'Stripe', 'WordPress'], price='6&nbsp;990 zł',
         demo=web(dict(crumbs=['Sklepy', 'sklep.twojafirma.pl'], url='sklep.twojafirma.pl', ly_t='Sekcje', tap=2,
                       layers=[('list', 'Nawigacja'), ('image', 'Baner'), ('cart', 'Produkty'), ('card', 'Płatności')],
                       page=dict(dark=1, brand='Twój Sklep', links=['Nowości', 'Kategorie', 'Koszyk'], nav_btn='Koszyk · 0', kick='Nowa kolekcja', h='Produkty, które polubisz',
                                 p='Darmowa dostawa od 200 zł, płatność BLIK i kartą.', cta='Zobacz produkty',
                                 sec=('shop', 'Produkty', [('Kubek ceramiczny', '59 zł'), ('Lampka biurkowa', '189 zł'), ('Notes lniany', '39 zł')])),
                       end=('checks', 'Płatności', ['BLIK', 'Karta płatnicza', 'Szybki przelew', 'Potwierdzenie e-mailem']),
                       toast=('cart', 'Sklep opublikowany', 'Płatności BLIK i kartą są aktywne')))),
    dict(slug='seo', icon='<path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>', t='SEO i Profil Firmy w Google',
         p='Widoczność w wyszukiwarce i w Mapach Google.', ex='strony usług i dane strukturalne pod lokalne wyszukiwanie.',
         h='SEO i Profil Firmy <em>w Google</em>',
         lead='Dbamy o to, aby Twoja firma była widoczna w wyszukiwarce i w Mapach Google: technika strony, treści pod lokalne wyszukiwania, dane strukturalne i uporządkowany Profil Firmy w Google.',
         steps=['Audyt: szybkość, indeksowanie, błędy techniczne i konkurencja w okolicy.', 'Strony usług i treści pod frazy, których szukają Twoi klienci.',
                'Dane strukturalne, mapa witryny i połączenie z Search Console.', 'Profil Firmy w Google: kategorie, usługi, zdjęcia i godziny otwarcia.'],
         gains=['Klienci z okolicy łatwiej znajdują Twoją firmę.', 'Strona technicznie gotowa do indeksowania.',
                'Spójne dane firmy w wyszukiwarce i w Mapach.', 'Jasny plan dalszych działań zamiast zgadywania.'],
         example='Firma usługowa działająca lokalnie: osobne strony dla każdej usługi, dane strukturalne LocalBusiness, mapa witryny zgłoszona w Search Console i uzupełniony Profil Firmy w Google z kategoriami i godzinami.',
         tags=['Search Console', 'Profil Firmy w Google', 'Schema.org', 'WordPress'], price='1&nbsp;490 zł',
         demo=web(dict(crumbs=['Strony', 'twojafirma.pl'], url='twojafirma.pl/uslugi', ly_t='Strony', tap=2,
                       layers=[('home', 'Strona główna'), ('list', 'Usługi'), ('chat', 'FAQ'), ('pin', 'Kontakt i dojazd')],
                       page=dict(brand='Twoja Firma', links=['Usługi', 'FAQ', 'Kontakt'], nav_btn='Zadzwoń', kick='Usługi lokalne', h='Serwis klimatyzacji w Twojej okolicy',
                                 p='Dojazd w ciągu 24 godzin, płatność kartą na miejscu.', cta='Umów wizytę',
                                 sec=('faq', 'FAQ', ['Ile trwa przegląd klimatyzacji?', 'Czy dojeżdżacie poza miasto?', 'Jak umówić wizytę?'])),
                       end=('checks', 'SEO', ['Tytuły i opisy stron', 'Dane strukturalne', 'Mapa witryny', 'Profil Firmy w Google']),
                       toast=('pin', 'Zmiany opublikowane', 'Mapa witryny wysłana do Search Console')))),
]
TABS.append(('6', 'Strony i sklepy', 'Strony, które sprzedają', web(STAGE['web']), c6, T6, ''))

# ---------- 7 · treści
c7 = [
    dict(slug='filmy', icon='<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m10.5 9.5 4 2.5-4 2.5z"/>', t='Filmy z lektorem AI',
         p='Instrukcje, reklamy i rolki z napisami.', ex='film instruktażowy bez kamery i studia.',
         h='Filmy z <em>lektorem AI</em>',
         lead='Instrukcje, reklamy i rolki z naturalnym głosem lektora i napisami słowo po słowie — bez kamery i studia. Jeden materiał przygotowujemy w formatach 16:9, 9:16 i 1:1.',
         steps=['Ustalamy cel filmu i piszemy scenariusz.', 'Przygotowujemy ujęcia: nagrania ekranu, grafiki lub wizualizacje AI.',
                'Dodajemy głos lektora AI, muzykę i napisy.', 'Eksportujemy w potrzebnych formatach, z jedną rundą poprawek.'],
         gains=['Film gotowy bez nagrań, aktorów i studia.', 'Spójny głos i styl we wszystkich materiałach.',
                'Napisy dla osób oglądających bez dźwięku.', 'Łatwa aktualizacja, gdy zmieni się produkt.'],
         example='Firma z produktem cyfrowym: krótki film instruktażowy pokazujący aktywację krok po kroku, z polskim lektorem AI i napisami, w wersji 16:9 na stronę i 9:16 na rolki.',
         tags=['ElevenLabs', 'Claude', 'OpenAI', 'Remotion'], price='790 zł',
         demo=video(dict(kind='film', crumbs=['Treści', 'Projekty wideo'], name='Instrukcja aktywacji', seg=['16:9', '9:16', '1:1'], pick=1,
                         words='Aktywacja w trzech krokach, bez dzwonienia do serwisu', rec='Lektor AI', tc='00:18 / 00:45',
                         side_t='Ustawienia', props=[('Lektor', 'mic', 'Polski, spokojny głos'), ('Napisy', 'cc', 'Słowo po słowie'), ('Format', 'phone', 'Rolka 9:16')],
                         ruler=['0:00', '0:10', '0:20', '0:30', '0:40'], clips=[(20, 'Wstęp'), (28, 'Krok 1'), (26, 'Krok 2'), (26, 'Krok 3')],
                         export=('Eksport MP4 · 9:16', 'Gotowe: instrukcja 9:16', '1080 × 1920 · z napisami')))),
    dict(slug='grafika', icon='<rect x="3.5" y="4.5" width="17" height="15" rx="3"/><circle cx="9" cy="10" r="1.8"/><path d="m4 18 5-5 4 4 3-3 4.5 4.5"/>', t='Grafika i zdjęcia produktowe',
         p='Wycinanie tła, wizualizacje i grafiki do mediów społecznościowych.', ex='zdjęcia produktów bez tła, w jednym stylu.',
         h='Grafika i <em>zdjęcia produktowe</em>',
         lead='Wycinamy tło, wyrównujemy światło i kadr, przygotowujemy wizualizacje i grafiki do mediów społecznościowych. Cały katalog wygląda spójnie — na stronie, w sklepie i w reklamach.',
         steps=['Zbieramy zdjęcia i ustalamy styl: tło, cień, kadr i proporcje.', 'AI wycina tło i wyrównuje ekspozycję każdego zdjęcia.',
                'Ręcznie sprawdzamy krawędzie i detale.', 'Eksportujemy w formatach do sklepu, marketplace’ów i mediów społecznościowych.'],
         gains=['Spójny wygląd całego katalogu.', 'Zdjęcia gotowe do sklepu bez sesji w studiu.',
                'Formaty pod każdy kanał z jednego zdjęcia.', 'Nowe produkty szybko dołączają w tym samym stylu.'],
         example='Sklep z wyposażeniem wnętrz: zdjęcia z telefonu zamienione na jednolite ujęcia na białym tle z delikatnym cieniem, plus kwadratowe wersje do mediów społecznościowych.',
         tags=['OpenAI', 'Higgsfield', 'FLUX', 'WebP'], price='490 zł',
         demo=video(dict(kind='photo', crumbs=['Treści', 'Zdjęcia produktów'], name='Katalog — zima 2026', seg=['Oryginał', 'Bez tła', 'Białe tło'], pick=2,
                         rec='Wycinanie AI', tc='zdjęcie 3 z 20', side_t='Styl',
                         props=[('Tło', 'image', 'Białe, jednolite'), ('Cień', 'spark', 'Delikatny, pod produktem'), ('Kadr', 'scan', 'Kwadrat i 4:5')],
                         batch='Partia: 20 zdjęć',
                         export=('Eksport 20 zdjęć…', 'Gotowe: 20 zdjęć', 'PNG i WebP · kwadrat i 4:5')))),
    dict(slug='teksty', icon='<path d="M4 6h9M8.5 4v2M6 6c.5 3 2.5 5.5 5.5 6.5M11 6c-.6 2.8-2.6 5.3-6 7"/><path d="m13 20 3.5-8 3.5 8M14.2 17.5h4.6"/>', t='Teksty i tłumaczenia',
         p='PL, EN, UA, DE — strony, oferty i opisy produktów.', ex='wersja strony w trzech językach w jeden dzień.',
         h='Teksty <em>i tłumaczenia</em>',
         lead='Piszemy i tłumaczymy strony, oferty i opisy produktów po polsku, angielsku, ukraińsku i niemiecku. AI przyspiesza pracę, a człowiek dba o ton, terminologię i poprawność.',
         steps=['Zbieramy materiały, słownik firmowy i przykłady tonu.', 'AI przygotowuje pierwszą wersję tekstów i tłumaczeń.',
                'Redagujemy, sprawdzamy terminologię i dopasowujemy teksty do rynku.', 'Wdrażamy treści na stronie albo przekazujemy pliki.'],
         gains=['Strona w kilku językach bez długiego czekania.', 'Spójna terminologia we wszystkich materiałach.',
                'Teksty pisane pod klienta i pod wyszukiwarkę.', 'Łatwe dodanie kolejnego języka w przyszłości.'],
         example='Firma usługowa wchodząca na nowe rynki: strona w wersji polskiej, angielskiej i ukraińskiej przygotowana w jeden dzień, z jednolitą terminologią i przetłumaczonymi opisami dla wyszukiwarki.',
         tags=['Claude', 'OpenAI', 'DeepL', 'WordPress'], price='690 zł',
         demo=doc(dict(crumbs=['Treści', 'Tłumaczenia'], form_t='Nowe tłumaczenie', ai=1,
                       sel=('Język', 'Wybierz język', ['Angielski (EN)', 'Ukraiński (UA)', 'Niemiecki (DE)'], 2),
                       form=[('Nagłówek', 'Gotowe', 5, '40%'), ('Opis usług', 'Gotowe', 5, '40%'), ('Przyciski i menu', 'Gotowe', 6, '40%')],
                       src=('globe', 'Słownik firmowy zastosowany'), btn=('check', 'Zatwierdź i wdroż'),
                       title='Strona główna · DE', title_s='Strona główna · DE', no='twojafirma.pl/de',
                       rows=[('Nagłówek', 'Renovierung ohne Stress', 5, '60%', 0), ('Opis', 'Festpreis und Termin schriftlich', 5, '84%', 0), ('Przycisk', 'Angebot anfordern', 6, '50%', 0),
                             ('Menu', 'Leistungen · Preise · Kontakt', 6, '76%', 0)],
                       sig=('', ''), stamp='Wdrożono',
                       toast=('globe', 'Wersja DE opublikowana', 'twojafirma.pl/de — razem z opisami SEO')))),
]
TABS.append(('7', 'Treści i marketing AI', 'Wideo, grafika i teksty na dużą skalę', video(STAGE['vid']), c7, T7, ''))


# ---------- 8 · projektowanie 3D
# Sceny w czystym CSS 3D (bez bibliotek): bryły z płaskich ścian, ruch tylko przez transform.
# Osie CSS: x w prawo, y w dół (podłoga y=0, w górę ujemnie), z do widza; 1em w .s3-obj = 100 mm modelu.
import math


def cub(x, y, z, w, h, d):
    """prostopadłościan: środek (x, y, z), wymiary w × h × d (em)"""
    r = lambda v: f'{round(v, 3):g}'
    F = [('f', w, h, f'translateZ({r(d / 2)}em)'), ('k', w, h, f'rotateY(180deg) translateZ({r(d / 2)}em)'),
         ('r', d, h, f'rotateY(90deg) translateZ({r(w / 2)}em)'), ('l', d, h, f'rotateY(-90deg) translateZ({r(w / 2)}em)'),
         ('t', w, d, f'rotateX(90deg) translateZ({r(h / 2)}em)'), ('u', w, d, f'rotateX(-90deg) translateZ({r(h / 2)}em)')]
    return ''.join(f'<i class="s3-{c}" style="width:{r(fw)}em;height:{r(fh)}em;margin:-{r(fh / 2)}em 0 0 -{r(fw / 2)}em;'
                   f'transform:translate3d({r(x)}em,{r(y)}em,{r(z)}em) {tr}"></i>' for c, fw, fh, tr in F)


CHAIR = [(0, -4.5, 0, 4.6, .45, 4.4),                                          # siedzisko 460 × 440
         (-1.95, -2.15, 1.85, .4, 4.3, .4), (1.95, -2.15, 1.85, .4, 4.3, .4),  # przednie nogi
         (-1.95, -4.6, -1.85, .4, 9.2, .4), (1.95, -4.6, -1.85, .4, 9.2, .4),  # tylne nogi z oparciem
         (0, -7.75, -1.85, 3.5, 1.9, .3),                                      # oparcie
         (-1.95, -1.3, 0, .25, .25, 3.3), (1.95, -1.3, 0, .25, .25, 3.3)]      # łączniki


def chair():
    return ''.join(cub(*p) for p in CHAIR)


GZ = ('<svg class="s3-gz" viewBox="0 0 44 44" aria-hidden="true"><path class="x" d="M15 29h19"/><path class="y" d="M15 29V9"/><path class="z" d="m15 29-9 9"/>'
      '<text x="36" y="32">X</text><text x="12" y="7">Y</text><text x="0" y="43">Z</text></svg>')
PIN = '<svg viewBox="0 0 24 32" aria-hidden="true"><path d="M12 31S2 19.5 2 12a10 10 0 0 1 20 0c0 7.5-10 19-10 19z"/><circle cx="12" cy="12" r="4"/></svg>'


def vp(inner, cls='', hud=''):
    return f'<div class="s3-vp{cls}"><div class="s3-cam"><i class="s3-floor"></i>{inner}</div>{GZ}{hud}</div>'


def m3d(d):
    """edytor modelu: siatka → bryła → render → eksport"""
    seg = (f'<span class="sol-seg"><span class="on" data-e="4">{ic("layers")}<span>{d["modes"][0]}</span></span>'
           f'<span data-cur="3" data-tap="4" data-o="4" data-e="6">{ic("cube")}<span>{d["modes"][1]}</span></span>'
           f'<span data-cur="5" data-tap="6" data-o="6">{ic("spark")}<span>{d["modes"][2]}</span></span></span>')
    tb = (f'<div class="sol-tb">{seg}<span class="sol-sp"></span><span class="s3-poly">{d["poly"]}</span>'
          f'<span class="sol-btn is-pri" data-cur="7" data-tap="8"><span class="sol-sw"><span class="sol-xo" data-e="9">{d["btn"][0]}</span><span class="sol-x" data-s="9">{d["btn"][1]}</span></span></span>'
          f'<span class="sol-prog sol-x" data-s="8" data-e="9"><i></i></span></div>')
    ly = (f'<div class="sol-ly"><b class="sol-ly-t">{d["ly_t"]}</b>'
          + ''.join(f'<span class="sol-ly-r{" sol-on" if k == 0 else ""}">{ic(i)}<span>{t}</span></span>' for k, (i, t) in enumerate(d['objs'])) + '</div>')
    pr = (f'<div class="s3-pr"><b class="sol-ly-t">{d["pr_t"]}</b>'
          + ''.join(f'<span class="s3-row"><span class="s3-k">{k}</span>{fv(v, s, "64%")}</span>' for k, v, s in d['props']) + '</div>')
    obj = (f'<i class="s3-sh"></i><div class="s3-spin"><div class="s3-obj">{chair()}</div>'
           f'<div class="s3-obj s3-bbx">{cub(0, -4.6, 0, 4.6, 9.2, 4.4)}</div></div>')
    main = f'<div class="sol-main s3-m s3-ed">{tb}<div class="s3-wb">{ly}{vp(obj, "", "<span class=\"s3-hud\">" + d["hud"] + "</span>")}{pr}</div></div>'
    body = app(d['crumbs'], 'cube', main) + toast(d['toast'][0], d['toast'][1], d['toast'][2], 10)
    return scene('3d', '300 1100 1900 2400 3300 3800 4800 5300 6300 6900', body)


def cfg3d(d):
    """konfigurator na stronie sklepu: obracany model, zmiana wykończenia, koszyk"""
    tb = (f'<div class="sol-tb sol-wtb"><span class="sol-url">{ic("globe")}<span>{d["url"]}</span></span><span class="sol-sp"></span>'
          f'<span class="sol-btn sol-btn-pv">{ic("phone")}<span>{d["pv"]}</span></span></div>')
    att = ['class="s3-swc on" data-e="3"', 'class="s3-swc" data-cur="2" data-tap="3" data-o="3" data-e="5"', 'class="s3-swc" data-cur="4" data-tap="5" data-o="5"']
    sws = ''.join(f'<span {att[k]} style="--c:{c}"></span>' for k, (n, c) in enumerate(d['sw']))
    names = (f'<span class="sol-sw s3-swn"><span class="sol-xo" data-e="3">{d["sw"][0][0]}</span>'
             f'<span class="sol-x" data-s="3" data-e="5">{d["sw"][1][0]}</span><span class="sol-x" data-s="5">{d["sw"][2][0]}</span></span>')
    chips = ''.join(f'<span class="s3-chip">{ic(i)}<span>{t}</span></span>' for i, t in d['chips'])
    viewer = vp(f'<i class="s3-sh s3-on"></i><div class="s3-spin"><div class="s3-obj s3-solid">{chair()}</div></div>', ' s3-cfg', f'<span class="s3-chips">{chips}</span>')
    info = (f'<div class="s3-info sol-x" data-s="1"><span class="s3-kick">{d["kick"]}</span><b class="s3-name">{d["name"]}</b><span class="s3-price">{d["price"]}</span>'
            f'<span class="s3-swl"><span>{d["sw_l"]}</span>{names}</span><span class="s3-sws">{sws}</span>'
            f'<span class="sol-btn is-pri s3-buy" data-cur="6" data-tap="7"><span class="sol-sw"><span class="sol-xo" data-e="7">{d["btn"][0]}</span><span class="sol-x" data-s="7">{d["btn"][1]}</span></span></span>'
            f'<span class="s3-note">{d["note"]}</span></div>')
    main = f'<div class="sol-main s3-m">{tb}<div class="s3-shop">{viewer}{info}</div></div>'
    body = app(d['crumbs'], 'web', main) + toast(d['toast'][0], d['toast'][1], d['toast'][2], 8)
    return scene('3d', '400 1200 1700 2600 3100 4000 4500 5400', body)


# plan 20 × 12 (m): pomieszczenia, ściany poziome (x1, x2, y) i pionowe (x, y1, y2) z przejściami
PLAN_ROOMS = [(0, 0, 8, 7), (8, 0, 6, 7), (14, 0, 6, 7), (0, 7, 12, 5), (12, 7, 4, 5), (16, 7, 4, 5)]
PLAN_H = [(0, 20, 0), (0, 3, 12), (5.5, 20, 12), (0, 5, 7), (6.5, 10, 7), (11.5, 15.5, 7), (17, 20, 7)]
PLAN_V = [(0, 0, 12), (20, 0, 12), (8, 0, 7), (14, 0, 7), (12, 7, 8.5), (12, 10, 12), (16, 7, 10), (16, 11.2, 12)]
WALL = 2.2


def plan3d(d):
    """rzut 2D → przestrzeń 3D: ściany rosną, wybór sali, droga od wejścia"""
    rooms = ''.join(f'<i class="s3-rm{" s3-hl" if k == d["hl"] else ""}" style="left:{x}em;top:{y}em;width:{w}em;height:{h}em"><b>{d["rooms"][k][0]}</b><small>{d["rooms"][k][1]}</small></i>'
                    for k, (x, y, w, h) in enumerate(PLAN_ROOMS))
    walls, n = '', 0
    for x1, x2, y in PLAN_H:
        walls += f'<i class="s3-w" style="left:{x1}em;top:{y - WALL:g}em;width:{x2 - x1:g}em;height:{WALL}em;--d:{n * 40}ms"></i>'; n += 1
    for x, y1, y2 in PLAN_V:
        walls += f'<i class="s3-w s3-wv" style="left:{x - WALL:g}em;top:{y1}em;width:{WALL}em;height:{y2 - y1:g}em;--d:{n * 40}ms"></i>'; n += 1
    route = f'<svg class="s3-route" viewBox="0 0 20 12" aria-hidden="true"><path pathLength="100" d="{d["route"]}"/></svg>'
    pin = f'<span class="s3-pin" style="left:{d["pin"][0]}em;top:{d["pin"][1]}em">{PIN}</span>'
    plan = f'<div class="s3-plw"><div class="s3-plan">{rooms}{route}{walls}{pin}</div></div>'
    card = (f'<div class="s3-card sol-x" data-s="5"><b>{d["card"][0]}</b><span>{d["card"][1]}</span>'
            f'<span class="sol-btn" data-cur="6" data-tap="7">{ic("route")}<span>{d["card"][2]}</span></span></div>')
    seg = (f'<span class="sol-seg"><span class="on" data-e="3">{ic("map")}<span>{d["modes"][0]}</span></span>'
           f'<span data-cur="2" data-tap="3" data-o="3">{ic("cube")}<span>{d["modes"][1]}</span></span></span>')
    tb = f'<div class="sol-tb">{seg}<span class="sol-sp"></span><span class="s3-poly">{ic("layers", "sol-i s3-pi")}{d["level"]}</span></div>'
    ly = (f'<div class="sol-ly"><b class="sol-ly-t">{d["ly_t"]}</b>'
          + ''.join(f'<span class="sol-ly-r"{" data-cur=\"4\" data-tap=\"5\" data-o=\"5\"" if k == d["hl"] else ""}>{ic("pin")}<span>{d["rooms"][k][0]}</span></span>'
                    for k in d['list']) + '</div>')
    main = f'<div class="sol-main s3-m">{tb}<div class="s3-wb s3-2c">{ly}<div class="s3-vp s3-pl">{plan}{card}{GZ}</div></div></div>'
    body = app(d['crumbs'], 'map', main) + toast(d['toast'][0], d['toast'][1], d['toast'][2], 8)
    return scene('3d', '300 900 1400 2800 3300 4200 4700 6000', body)


def _hgt(x, z):
    """ukształtowanie terenu (umowne), x 0–1 w poprzek, z -1–1 w głąb"""
    return max(.15, 5.2 * math.exp(-((x - .56) ** 2 / .045 + (z + .15) ** 2 / .32)) + 2.7 * math.exp(-((x - .2) ** 2 / .018 + (z - .35) ** 2 / .22))
               + 1.8 * math.exp(-((x - .86) ** 2 / .02 + (z - .1) ** 2 / .5)) + .3 * math.sin(9 * x + 2 * z) + .2 * math.sin(17 * x - 5 * z + 1) + .55)


def terrain3d(d):
    """teren z prawdziwego ukształtowania (tu umowny), trasa i przelot kamery"""
    rows, route = 13, {j: .56 - (j - 6) * .045 + .02 * math.sin(j * 1.7) for j in range(6, 13)}
    pfs = ''
    for j in range(rows):
        z = -1 + 2 * j / (rows - 1)
        pts = [f'{i * 4:g},{70 - _hgt(i / 40, z) * 10:.1f}' for i in range(41)]
        svg = f'<path class="a" d="M0,70 L{" L".join(pts)} L160,70Z"/><polyline class="l" points="{" ".join(pts)}"/>'
        if j in route:
            cx, cy = route[j] * 160, 70 - _hgt(route[j], z) * 10
            svg += f'<circle class="s3-rd" style="--k:{j - 6}" cx="{cx:.1f}" cy="{cy:.1f}" r="2.6"/>'
            if j == 6:
                svg += f'<path class="s3-flag" d="M{cx:.1f},{cy - 2:.1f}v-11l8,3-8,3"/>'
        pfs += f'<span class="s3-pf" style="transform:translateZ({z * 6:.2f}em)"><svg viewBox="0 0 160 70" preserveAspectRatio="none" aria-hidden="true">{svg}</svg></span>'
    prof = [70 - _hgt(route[j], -1 + 2 * j / (rows - 1)) * 10 for j in range(6, 13)]
    lo, hi = min(prof), max(prof)
    cp = [f'{k * 100 / 6:.1f},{4 + (v - lo) / (hi - lo) * 30:.1f}' for k, v in enumerate(prof)]
    chart = (f'<span class="s3-cht"><b class="sol-ly-t">{d["chart"]}</b><svg class="s3-ch" viewBox="0 0 100 40" preserveAspectRatio="none" aria-hidden="true">'
             f'<path class="a" d="M0,40 L{" L".join(cp)} L100,40Z"/><polyline class="l" points="{" ".join(cp)}"/><line class="s3-mk" x1="0" y1="0" x2="0" y2="40"/></svg></span>')
    seg = (f'<span class="sol-seg"><span class="on" data-e="3">{ic("mount")}<span>{d["modes"][0]}</span></span>'
           f'<span data-cur="2" data-tap="3" data-o="3" data-e="5">{ic("route")}<span>{d["modes"][1]}</span></span>'
           f'<span data-cur="4" data-tap="5" data-o="5">{ic("play")}<span>{d["modes"][2]}</span></span></span>')
    tb = f'<div class="sol-tb">{seg}<span class="sol-sp"></span><span class="s3-poly">{d["src"]}</span></div>'
    pr = (f'<div class="s3-pr"><b class="sol-ly-t">{d["pr_t"]}</b>'
          + ''.join(f'<span class="s3-row"><span class="s3-k">{k}</span>{fv(v, 3, "60%")}</span>' for k, v in d['props']) + chart + '</div>')
    view = vp(f'<div class="s3-ter">{pfs}</div>', ' s3-tv')
    main = f'<div class="sol-main s3-m">{tb}<div class="s3-wb s3-2r">{view}{pr}</div></div>'
    body = app(d['crumbs'], 'map', main) + toast(d['toast'][0], d['toast'][1], d['toast'][2], 6)
    return scene('3d', '300 1000 1500 2700 3200 5200', body)


T8 = 'Projektowanie 3D'
M3D = dict(crumbs=['Projekty 3D', 'Krzesło Lina'], modes=['Siatka', 'Bryła', 'Render'], poly='12 480 wielokątów', btn=('Eksportuj GLB', 'Wyeksportowano'),
           ly_t='Obiekty', objs=[('cube', 'Siedzisko'), ('cube', 'Nogi i łączniki'), ('cube', 'Oparcie'), ('layers', 'Wymiary')],
           pr_t='Właściwości', props=[('Szerokość', '460 mm', 2), ('Głębokość', '440 mm', 2), ('Wysokość', '920 mm', 2), ('Materiał', 'Dąb olejowany', 6)],
           hud='Perspektywa · krzeslo-lina.glb', toast=('cube', 'Model gotowy', 'krzeslo-lina.glb · z materiałami i wymiarami'))
c8 = [
    dict(slug='modele-3d', icon='<path d="M12 3 4 7.5v9L12 21l8-4.5v-9z"/><path d="m4 7.5 8 4.5 8-4.5M12 12v9"/>', t='Modele 3D',
         p='Produkty i przedmioty odwzorowane w 3D co do milimetra.', ex='model krzesła z wymiarów producenta, gotowy do sklepu i renderów.',
         h='Modele <em>3D</em>',
         lead='Odwzorowujemy produkty, przedmioty i detale w 3D na podstawie prawdziwych wymiarów: rysunków, zdjęć albo pomiarów. Jeden model służy potem wszędzie: na stronie, w sklepie, w renderach, filmach i materiałach dla handlowców.',
         steps=['Zbieramy wymiary, rysunki techniczne, zdjęcia i próbki materiałów.', 'Budujemy model: najpierw siatkę, potem bryłę zgodną z wymiarami.',
                'Nakładamy materiały, kolory i światło, a detale sprawdzamy ze zdjęciami.', 'Przekazujemy pliki w potrzebnych formatach: GLB, USDZ, OBJ i rendery PNG.'],
         gains=['Produkt pokazany dokładnie, bez sesji zdjęciowej.', 'Każdy kolor i wariant bez fotografowania od nowa.',
                'Jeden model do strony, sklepu, reklam i druku.', 'Model zostaje u Ciebie na kolejne materiały.'],
         example='Producent mebli: model krzesła wykonany z wymiarów i zdjęć, w trzech wykończeniach drewna. Z jednego modelu powstają rendery do katalogu, zdjęcia do sklepu na białym tle i obracany podgląd 3D na stronie.',
         more=[('Co dostajesz', ['Model 3D w formacie GLB lub USDZ, gotowy do strony i AR.', 'Rendery w wysokiej rozdzielczości: na białym tle i w aranżacjach.', 'Pliki źródłowe do dalszych zmian.']),
               ('Czego potrzebujemy', ['Wymiary albo rysunek techniczny.', 'Zdjęcia produktu z kilku stron.', 'Próbki lub zdjęcia materiałów i kolorów.'])],
         tags=['Blender', 'glTF', 'USDZ', 'Three.js'], price=None, nocennik=True,
         demo=m3d(dict(M3D, props=[('Szerokość', '460 mm', 2), ('Głębokość', '440 mm', 2), ('Wysokość', '920 mm', 2), ('Materiał', 'Orzech, olej', 6)])),),
    dict(slug='strony-3d', icon='<rect x="3" y="4.5" width="18" height="15" rx="2.5"/><path d="M3 9h18"/><path d="m12 11.5-3.5 2v3.5l3.5 2 3.5-2v-3.5z"/>', t='Strony i aplikacje 3D',
         p='Obracany podgląd, konfigurator i AR prosto w przeglądarce.', ex='konfigurator krzesła: kolor zmienia się na żywo, bez przeładowania.',
         h='Strony i aplikacje <em>3D</em>',
         lead='Model 3D, który klient obraca palcem na telefonie, przybliża i ogląda w wybranym kolorze. Budujemy konfiguratory produktów, interaktywne prezentacje i podgląd w rozszerzonej rzeczywistości (AR). Działają w przeglądarce, bez instalowania aplikacji.',
         steps=['Ustalamy, co klient ma zobaczyć i wybrać: kolory, warianty, wymiary.', 'Optymalizujemy model, żeby szybko wczytywał się na telefonie.',
                'Budujemy podgląd 3D lub konfigurator i łączymy go z koszykiem albo formularzem.', 'Dodajemy AR, testujemy na telefonach i komputerach, publikujemy.'],
         gains=['Klient widzi produkt z każdej strony, zanim kupi.', 'Mniej pytań o kolory, wymiary i warianty.',
                'Prezentacja, która wyróżnia stronę na tle konkurencji.', 'Działa w przeglądarce, na telefonie i komputerze.'],
         example='Sklep z meblami: na karcie produktu obracany model krzesła z wyborem trzech wykończeń. Wybrany wariant trafia od razu do koszyka, a na telefonie przycisk AR pokazuje krzesło w pokoju klienta.',
         more=[('Co dostajesz', ['Podgląd 3D lub konfigurator osadzony na Twojej stronie.', 'Wersję AR na telefony z Androidem i iPhone’y.', 'Połączenie z koszykiem, formularzem lub CRM.']),
               ('Czego potrzebujemy', ['Model 3D albo materiały do jego wykonania.', 'Listę wariantów i cen.', 'Dostęp do strony lub sklepu.'])],
         tags=['Three.js', 'WebGL', 'model-viewer', 'WooCommerce', 'Shopify'], price=None, nocennik=True,
         demo=cfg3d(dict(crumbs=['Strony', 'sklep.twojafirma.pl'], url='sklep.twojafirma.pl/krzeslo-lina', pv='Telefon', kick='Kolekcja Lina', name='Krzesło Lina', price='1 290 zł',
                         sw_l='Wykończenie:', sw=[('Dąb', '#c99a6b'), ('Orzech', '#7b4f31'), ('Czarny', '#2f2a27')],
                         chips=[('rotate', 'Obróć 360°'), ('ar', 'Zobacz u siebie (AR)')], btn=('Dodaj do koszyka', 'Dodano do koszyka'),
                         note='Dostawa 5–7 dni · zwrot do 14 dni', toast=('cart', 'Dodano do koszyka', 'Krzesło Lina · wykończenie czarne')))),
    dict(slug='plany-3d', icon='<path d="M9 4 3.5 6v14L9 18l6 2 5.5-2V4L15 6z"/><path d="M9 4v14M15 6v14"/>', t='Plany i przestrzenie',
         p='Budynki, sale i obiekty w 3D, z wyborem miejsca i drogą.', ex='interaktywny plan obiektu z salami i dojściem od wejścia.',
         h='Plany <em>i przestrzenie</em>',
         lead='Zamieniamy rzuty, plany i pomiary w przestrzeń 3D, po której można się poruszać: biuro, halę, centrum konferencyjne, kampus albo stadion. Gość wybiera salę lub miejsce, widzi widok z niego i drogę od wejścia.',
         steps=['Zbieramy rzuty budynku (PDF, DWG lub zdjęcia planów) i listę pomieszczeń.', 'Budujemy model: ściany, piętra, sale i najważniejsze punkty.',
                'Dodajemy opisy, wybór miejsc, widoki i trasy od wejścia.', 'Publikujemy na stronie i aktualizujemy przy zmianach w obiekcie.'],
         gains=['Goście szybciej znajdują salę, stoisko lub miejsce.', 'Wybór miejsca na podstawie prawdziwego widoku.',
                'Mniej pytań o dojście i organizację w dniu wydarzenia.', 'Jeden plan do strony, aplikacji i ekranów na miejscu.'],
         example='Międzynarodowe forum: interaktywna mapa 3D budynków, w których odbywa się wydarzenie. Uczestnik wybiera salę z programu i od razu widzi, w którym budynku się znajduje.',
         more=[('Co dostajesz', ['Interaktywny plan 3D na stronie lub w aplikacji.', 'Opisy sal, miejsc i punktów oraz wybór na planie.', 'Wersję do wyświetlania na ekranach w obiekcie.']),
               ('Czego potrzebujemy', ['Rzuty pięter lub plan obiektu.', 'Listę sal i miejsc z opisami.', 'Zdjęcia wnętrz, jeśli mają być widoki z miejsc.'])],
         tags=['Three.js', 'Blender', 'WebGL', 'AutoCAD'], price=None, nocennik=True,
         demo=plan3d(dict(crumbs=['Plany 3D', 'Centrum konferencyjne'], modes=['2D', '3D'], level='Piętro 1', ly_t='Sale', hl=1, list=[0, 1, 2, 4],
                          rooms=[('Sala A', '56 m²'), ('Sala B', '42 m²'), ('Biuro', '42 m²'), ('Foyer', '60 m²'), ('Kuchnia', '20 m²'), ('WC', '20 m²')],
                          route='M4.25 11.8V9.6H10.75V3.6', pin=(11, 3.4), card=('Sala B', '42 m² · 24 miejsca · Piętro 1', 'Pokaż drogę'),
                          toast=('route', 'Droga wyznaczona', 'Wejście → Sala B · około 1 minuty')))),
    dict(slug='projekty-3d', icon='<path d="m3 19 6.5-11 4 6.5 2.5-4L21 19z"/>', t='Projekty na zamówienie',
         p='Teren, trasy, symulacje i szkolenia w 3D.', ex='trasa narciarska odwzorowana na prawdziwym ukształtowaniu terenu.',
         h='Projekty 3D <em>na zamówienie</em>',
         lead='Gdy gotowe rozwiązanie nie wystarcza, budujemy projekt od podstaw: trasę na prawdziwym ukształtowaniu terenu, wirtualny spacer, symulator albo interaktywne szkolenie. Łączymy model 3D z danymi, animacją i logiką aplikacji.',
         steps=['Rozmawiamy o celu: kto będzie z tego korzystać i co ma zobaczyć lub zrobić.', 'Zbieramy dane: ukształtowanie terenu, plany, zdjęcia i scenariusze.',
                'Budujemy prototyp i sprawdzamy go z Tobą na telefonie i komputerze.', 'Dopracowujemy, publikujemy i przekazujemy pliki oraz dostępy.'],
         gains=['Projekt dopasowany do Twojego celu, a nie do szablonu.', 'Prawdziwe dane zamiast poglądowej grafiki.',
                'Wersja na stronę, do aplikacji i film z jednego modelu.', 'Prototyp do sprawdzenia, zanim powstanie całość.'],
         example='Ośrodek narciarski: trasa odwzorowana na danych wysokościowych terenu, z profilem zjazdu, nachyleniem i przelotem kamery wzdłuż trasy. Ten sam model służy na stronie i w filmie promocyjnym.',
         more=[('Co dostajesz', ['Działający prototyp, a potem gotowy projekt.', 'Wersję na stronę lub do aplikacji i film z przelotem kamery.', 'Pliki źródłowe i dostępy.']),
               ('Czego potrzebujemy', ['Opis celu i odbiorców.', 'Dane, plany lub zdjęcia miejsca.', 'Osobę do kontaktu po Twojej stronie.'])],
         tags=['Three.js', 'Blender', 'WebGL', 'Remotion'], price=None, nocennik=True,
         demo=terrain3d(dict(crumbs=['Projekty 3D', 'Trasa czerwona nr 3'], modes=['Teren', 'Trasa', 'Przelot'], src='Dane wysokościowe · siatka 1 m',
                             pr_t='Trasa', props=[('Długość', '2,4 km'), ('Przewyższenie', '520 m'), ('Nachylenie maks.', '32%'), ('Czas zjazdu', 'ok. 3 min')],
                             chart='Profil zjazdu', toast=('play', 'Przelot kamery gotowy', 'Film 4K i wersja 3D na stronę')))),
]
TABS.append(('8', T8, 'Modele, strony 3D i plany przestrzeni', m3d(M3D), c8, T8, ' sol-c4'))


# ================================================================== składanie sekcji
def build():
    tabs, screens, panels, tpls = [], [], [], []
    for k, (n, label, sub, sc, cards, crumb, extra) in enumerate(TABS):
        sel = 'true' if k == 0 else 'false'
        tabs.append(f'    <button class="sol-tab" type="button" role="tab" id="sol-t{n}" aria-controls="sol-p{n}" aria-selected="{sel}"{"" if k == 0 else " tabindex=\"-1\""}>'
                    f'<span class="sol-tab-n" aria-hidden="true">0{n}</span><span class="sol-tab-t">{label}</span><span class="sol-tab-s">{sub}</span><span class="sol-tab-bar" aria-hidden="true"><i></i></span></button>')
        screens.append('     ' + (sc.replace('class="sol-sc ', 'class="sol-sc is-on ', 1) if k == 0 else sc))
        lis = ''
        for c in cards:
            lis += (f'\n      <li class="sol-card" data-detail="dt-sol-{c["slug"]}"><span class="sol-ic" aria-hidden="true"><svg viewBox="0 0 24 24">{c["icon"]}</svg></span>'
                    f'<h3>{c["t"]}</h3><p>{c["p"]}</p><p class="sol-ex"><b>Przykład:</b> {c["ex"]}</p>'
                    f'<button class="dt-more" type="button" data-detail="dt-sol-{c["slug"]}">Szczegóły</button></li>')
            tpls.append(win(c['slug'], crumb, c['h'], c['lead'], c['demo'], c['steps'], c['gains'], c['example'], c['tags'], c['price'], c.get('more'), c.get('nocennik', False)))
        panels.append(f'    <div class="sol-panel" role="tabpanel" id="sol-p{n}" aria-labelledby="sol-t{n}" tabindex="0"{"" if k == 0 else " hidden"}>\n'
                      f'     <ul class="sol-cards{extra}">{lis}\n     </ul>\n    </div>')
    html = f'''<section class="sol" id="rozwiazania">
 {sprite()}
 <div class="wrap">
  <div class="sec-head center" data-reveal><span class="eyebrow">Rozwiązania</span><h2 class="h2">Wszystko, co w Twojej firmie może <em>działać samo</em></h2><p class="lead">Projektujemy i wdrażamy asystentów AI, automatyzacje, integracje, aplikacje, strony i projekty 3D — dla każdej branży i każdego procesu.</p></div>

  <div class="sol-ui" data-reveal style="--i:1">
   <div class="sol-tabs" role="tablist" aria-label="Rozwiązania" aria-orientation="vertical">
{chr(10).join(tabs)}
   </div>

   <div class="sol-stage" aria-hidden="true">
    <div class="sol-screen">
{chr(10).join(screens)}
    </div>
   </div>

   <div class="sol-panels">
{chr(10).join(panels)}
   </div>
  </div>
  <div class="sol-cta" data-reveal><a class="btn btn-blue" href="https://wa.me/48500864204" target="_blank" rel="noopener">Porozmawiajmy o Twoim procesie <span class="arr">→</span></a></div>
 </div>
{chr(10).join(tpls)}
</section>
'''
    OUT.write_text(html, encoding='utf-8')
    print('written', OUT, len(html), 'bytes,', len(tpls), 'windows')


if __name__ == '__main__':
    build()
