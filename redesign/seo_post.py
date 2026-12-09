"""SEO / GEO pass on every built page, after it is translated (so nothing here becomes an i18n unit).

- inLanguage in every JSON-LD block = the language of the page (was always "pl")
- the business entity: address (city only), service area, opening hours, the founder's other spellings
- one more JSON-LD block per page: WebPage (+ BreadcrumbList), and per page type
  Service (integration pages), ItemList of all integrations (/integrations/), OfferCatalog (/pricing/)
- og:image / twitter:image per page type and language (shots/og/<type>-<lang>.jpg)
"""
import re, json, html, datetime

SITE = 'https://pawelsweb.pl'
HL = {'pl': 'pl', 'en': 'en', 'ua': 'uk'}
PATH = {'pl': '/', 'en': '/en/', 'ua': '/ua/'}
T = {
    'pl': dict(home='Strona główna', apps='Integracje', poland='Polska', eu='Unia Europejska', usa='Stany Zjednoczone'),
    'en': dict(home='Home', apps='Integrations', poland='Poland', eu='European Union', usa='United States'),
    'ua': dict(home='Головна', apps='Інтеграції', poland='Польща', eu='Європейський Союз', usa='США'),
}
TODAY = datetime.date.today().isoformat()
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
clean = lambda h: html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h or '')).strip())


def kind(page):
    if not page: return 'home'
    if page.startswith('integrations/') and page != 'integrations/': return 'app'
    return {'web/': 'web', 'pricing/': 'pricing', 'integrations/': 'apps', 'privacy/': 'privacy'}.get(page, 'other')


def og_image(page, lang):
    k = kind(page)
    k = {'app': 'apps', 'privacy': 'home', 'other': 'home'}.get(k, k)
    return f'{SITE}/shots/og/{k}-{lang}.jpg'


def area(lang):
    t = T[lang]
    return [{'@type': 'Country', 'name': t['poland']}, {'@type': 'Place', 'name': t['eu']}, {'@type': 'Country', 'name': t['usa']}]


def _fix_nodes(d, lang, img):
    nodes = d.get('@graph', [d]) if isinstance(d, dict) else d
    for n in nodes:
        if not isinstance(n, dict): continue
        if n.get('@type') == 'WebSite':
            n['inLanguage'] = ['pl', 'en', 'uk']
        elif 'inLanguage' in n:
            n['inLanguage'] = HL[lang]
        if n.get('@type') == 'ProfessionalService':
            n['image'] = img
            n['address'] = {'@type': 'PostalAddress', 'addressLocality': 'Bielsko-Biała', 'addressRegion': 'śląskie', 'addressCountry': 'PL'}
            n['areaServed'] = area(lang)
            n['openingHoursSpecification'] = [{'@type': 'OpeningHoursSpecification',
                                               'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'],
                                               'opens': '09:00', 'closes': '18:00'}]
            n['knowsLanguage'] = ['pl', 'uk', 'en']
        if n.get('@type') == 'Person':
            n['alternateName'] = ['Pavlo Stelmakh', 'Павло Стельмах']
            n['knowsLanguage'] = ['pl', 'uk', 'en']
    return d


def catalog(doc):
    """hasOfferCatalog of the business entity on a (translated) home page."""
    for m in LD.finditer(doc):
        d = json.loads(m.group(2))
        for n in d.get('@graph', []):
            if n.get('@type') == 'ProfessionalService' and n.get('hasOfferCatalog'):
                return n['hasOfferCatalog']
    return None


def post(doc, lang, page, ctx):
    url = SITE + PATH[lang] + page
    img = og_image(page, lang)
    k = kind(page)
    # 1) existing JSON-LD: language, business details
    doc = LD.sub(lambda m: m.group(1) + '\n' + json.dumps(_fix_nodes(json.loads(m.group(2)), lang, img), ensure_ascii=False, indent=2) + '\n' + m.group(3), doc)
    # 2) og:image per page type / language
    doc = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*(")', lambda m: m.group(1) + img + m.group(2), doc)
    # 3) WebPage + BreadcrumbList (+ Service / ItemList / OfferCatalog)
    title = clean(re.search(r'<title>(.*?)</title>', doc, re.S).group(1))
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', doc).group(1))
    h1 = clean((re.search(r'<h1\b[^>]*>(.*?)</h1>', doc, re.S) or [None, ''])[1])
    home_url = SITE + PATH[lang]
    page_node = {'@type': {'apps': 'CollectionPage'}.get(k, 'WebPage'), '@id': url + '#webpage', 'url': url, 'name': title,
                 'description': desc, 'inLanguage': HL[lang], 'isPartOf': {'@id': SITE + '/#website'},
                 'about': {'@id': SITE + '/#business'}, 'dateModified': TODAY,
                 'primaryImageOfPage': {'@type': 'ImageObject', 'url': img, 'width': 1200, 'height': 630}}
    graph = [page_node]
    if page:
        crumbs = [(T[lang]['home'], home_url)]
        if k == 'app':
            crumbs.append((T[lang]['apps'], home_url + 'integrations/'))
            crumbs.append((h1 or title, url))
        else:
            crumbs.append((h1 or title, url))
        graph.append({'@type': 'BreadcrumbList', '@id': url + '#breadcrumb',
                      'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs)]})
        page_node['breadcrumb'] = {'@id': url + '#breadcrumb'}
    if k == 'app':
        cat = clean((re.search(r'<span class="ax-cat">(.*?)</span>', doc, re.S) or [None, ''])[1])
        svc = {'@type': 'Service', '@id': url + '#service', 'name': h1, 'serviceType': h1, 'description': desc, 'url': url,
               'provider': {'@id': SITE + '/#business'}, 'areaServed': area(lang), 'inLanguage': HL[lang]}
        if cat: svc['category'] = cat
        graph.append(svc)
        page_node['mainEntity'] = {'@id': url + '#service'}
    if k == 'apps':
        items = re.findall(r'<a class="int-tile" href="([^"]+)">.*?<span class="int-nm">(.*?)</span>', doc, re.S)
        seen, li = set(), []
        for href, name in items:
            if href in seen: continue
            seen.add(href)
            li.append({'@type': 'ListItem', 'position': len(li) + 1, 'name': clean(name).replace('­', ''), 'url': SITE + href})
        graph.append({'@type': 'ItemList', '@id': url + '#apps', 'numberOfItems': len(li), 'itemListElement': li})
        page_node['mainEntity'] = {'@id': url + '#apps'}
    if k == 'pricing' and ctx.get(('catalog', lang)):
        oc = dict(ctx[('catalog', lang)]); oc['@id'] = url + '#catalog'; oc['provider'] = {'@id': SITE + '/#business'}
        graph.append(oc)
        page_node['mainEntity'] = {'@id': url + '#catalog'}
    if k == 'home':
        ctx[('catalog', lang)] = catalog(doc)
    block = '<script type="application/ld+json">\n' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=2) + '\n</script>\n'
    assert doc.count('</body>') == 1, page
    return doc.replace('</body>', block + '</body>', 1)
