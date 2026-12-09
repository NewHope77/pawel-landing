"""GEO: /llms.txt (short map for AI assistants) and /llms-full.txt (all facts), written from the built site.

Sources: built Polish pages (business JSON-LD, FAQ, integrations), sections/cennik_build.py (prices),
the works parsed by build_v2.py. Run by build_v2.py after the pages are written.
"""
import re, json, html, pathlib, datetime, sys

SITE = 'https://pawelsweb.pl'
clean = lambda h: html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h or '')).strip())


def pln(v):
    return f'{v:,}'.replace(',', ' ') + ' zł'


def ld_graph(doc):
    out = []
    for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', doc, re.S):
        d = json.loads(blk)
        out += d.get('@graph', [d])
    return out


def write(root, works):
    root = pathlib.Path(root)
    sys.path.insert(0, str(root / 'redesign' / 'sections'))
    import cennik_build as cb
    home = (root / 'index.html').read_text(encoding='utf-8')
    g = ld_graph(home)
    biz = next(n for n in g if n.get('@type') == 'ProfessionalService')
    faq = next((n for n in g if n.get('@type') == 'FAQPage'), {'mainEntity': []})['mainEntity']
    web = (root / 'web' / 'index.html').read_text(encoding='utf-8')
    web_faq = next((n for n in ld_graph(web) if n.get('@type') == 'FAQPage'), {'mainEntity': []})['mainEntity']
    hub = (root / 'integrations' / 'index.html').read_text(encoding='utf-8')
    cats = dict(re.findall(r'<button type="button" class="int-chip" data-f="([a-z-]+)"[^>]*>(.*?)</button>', hub))
    apps = re.findall(r'<li class="int-cell" data-cat="([a-z-]+)"[^>]*><a class="int-tile" href="([^"]+)">.*?<span class="int-nm">(.*?)</span>', hub, re.S)
    seen, by_cat = set(), {}
    for cat, href, name in apps:
        if href in seen: continue
        seen.add(href)
        by_cat.setdefault(cat, []).append((clean(name).replace('­', ''), SITE + href))
    app_desc = {}
    for _, href, name in apps:
        f = root / href.strip('/') / 'index.html'
        if f.exists():
            m = re.search(r'<meta name="description" content="([^"]*)"', f.read_text(encoding='utf-8'))
            app_desc[SITE + href] = html.unescape(m.group(1)) if m else ''
    today = datetime.date.today().isoformat()

    head = f"""# Paweł Stelmakh — studio AI, automatyzacji i stron internetowych

> {biz['description']} Studio prowadzi Paweł Stelmakh z Bielska-Białej; współpraca zdalnie lub na miejscu, po polsku, angielsku i ukraińsku. Ceny AI i automatyzacji to ceny startowe netto („od”), ceny stron i SEO są stałe; ostateczna cena jest podawana na piśmie po krótkiej, bezpłatnej rozmowie.

Aktualizacja: {today}. Strona w trzech językach: polski {SITE}/, angielski {SITE}/en/, ukraiński {SITE}/ua/.

## Najważniejsze fakty

- Nazwa: Paweł Stelmakh — AI, automatyzacje i strony internetowe (domena pawelsweb.pl)
- Założyciel: Paweł Stelmakh (w LinkedIn: Pavlo Stelmakh) — https://www.linkedin.com/in/pavlostelmakh
- Siedziba: Bielsko-Biała, województwo śląskie, Polska; współpraca zdalna i osobiście
- Obszar: Polska, Unia Europejska, USA
- Języki współpracy: polski, angielski, ukraiński
- Kontakt: WhatsApp +48 500 864 204 (https://wa.me/48500864204), Telegram @Paulstelmakh (https://t.me/Paulstelmakh), e-mail {biz.get('email', '')}
- Godziny: poniedziałek–piątek 9:00–18:00 (czas warszawski), odpowiedź zwykle w kilka godzin
- Doświadczenie: studio prowadzi własny sklep internetowy z oprogramowaniem, który działa automatycznie 24/7 (płatności, wysyłka produktu i instrukcji PDF, asystent obsługi klienta, powiadomienia, archiwum dokumentów) — te same rozwiązania wdraża klientom
- Gwarancja dla stron: landing page gotowy w 2 dni robocze albo gratis (termin liczony od otrzymania tekstów, zdjęć i logo)
- Własność: kod, scenariusze automatyzacji i dostępy zostają u klienta

## Najważniejsze strony

- [Strona główna]({SITE}/): rozwiązania AI, wdrożenia, branże, zespół, proces, FAQ
- [Strony i SEO]({SITE}/web/): landing page, strona firmowa, sklep internetowy, SEO i GEO, realizacje
- [Cennik]({SITE}/pricing/): moduły AI, automatyzacji, CRM, aplikacji i treści AI z cenami startowymi oraz stałe ceny stron i SEO; kalkulator wyceny
- [Integracje]({SITE}/integrations/): {len(seen)} aplikacji, każda z własną stroną (co automatyzujemy, przykłady, FAQ)
- [Blog]({SITE}/blog/): poradniki o stronach, SEO i Wizytówce Google (po polsku)
- [Polityka prywatności]({SITE}/privacy/)
"""

    price = ['## Cennik — AI, automatyzacje, CRM, aplikacje (ceny startowe netto, PLN)', '']
    for title, sub, incl, mods in cb.CATS:
        price.append(f'### {title} — {sub}')
        price.append(incl)
        for m in mods:
            name, v = m[0], m[1]
            monthly = len(m) > 2 and m[2]
            if isinstance(v, dict):
                price.append(f'- {name}: od {pln(v["pln"])}{" / mies." if monthly else ""}')
            else:
                price.append(f'- {name}: {v}')
        price.append('')
    price += ['## Cennik — strony i SEO (PLN)', '']
    for title, *_rest in cb.WEB_CATS:
        mods = _rest[-1]
        price.append(f'### {title}')
        for m in mods:
            name, v = m[0], m[1]
            price.append(f'- {name}: {pln(v["pln"]) + " (cena stała)" if isinstance(v, dict) else v}')
        price.append('')

    wk = ['## Realizacje (wybrane projekty)', '']
    for w in works:
        link = w['href'] if w['href'] and w['href'].startswith('http') else ''
        name = f'[{w["title"]}]({link})' if link else w['title']
        status = {'wip': ' (w trakcie)', 'app-badge': ' (aplikacja)'}.get(w['badge_cls'], '')
        wk.append(f'- {name}{status} — {w["tag"]}: {w["desc"]}')
    wk.append('')

    ig = [f'## Integracje ({len(seen)} aplikacji)', '']
    for cat, items in by_cat.items():
        ig.append(f'- {clean(cats.get(cat, cat))}: ' + ', '.join(f'[{n}]({u})' for n, u in items))
    ig.append('')

    def qa(items, title):
        out = [f'## {title}', '']
        for q in items:
            out += [f'### {q["name"]}', q['acceptedAnswer']['text'], '']
        return out

    en = f"""## In English

Paweł Stelmakh (LinkedIn: Pavlo Stelmakh) runs a small studio in Bielsko-Biała, Poland, that designs and deploys AI assistants, business process automation, CRM integrations, custom apps, websites and online shops for companies in Poland, the EU and the USA. Work is remote, in English, Polish or Ukrainian. AI and automation modules have starting prices (net, PLN, also shown in EUR/USD on the pricing page); websites and SEO have fixed prices, e.g. a one-page website/landing page for 400 PLN, delivered in 2 working days or free. English site: {SITE}/en/ · pricing: {SITE}/en/pricing/ · integrations: {SITE}/en/integrations/ · contact: WhatsApp +48 500 864 204, Telegram @Paulstelmakh.
"""
    short = '\n'.join([head, *price, *wk, *ig, *qa(faq, 'FAQ'), en]).strip() + '\n'
    (root / 'llms.txt').write_text(short, encoding='utf-8')

    full_apps = [f'## Integracje — szczegóły', '']
    for cat, items in by_cat.items():
        full_apps.append(f'### {clean(cats.get(cat, cat))}')
        for n, u in items:
            full_apps.append(f'- [{n}]({u}): {app_desc.get(u, "")}')
        full_apps.append('')
    full = '\n'.join([head, *price, *wk, *full_apps, *qa(faq, 'FAQ — AI i automatyzacje'), *qa(web_faq, 'FAQ — strony i SEO'), en]).strip() + '\n'
    (root / 'llms-full.txt').write_text(full, encoding='utf-8')
    return len(short), len(full)
