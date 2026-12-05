#!/usr/bin/env python3
"""Pricing section (modules with starting prices + estimate builder) -> cennik.html.

Prices: atomify.ai module prices (USD, 2026-12) minus ~10 %, rounded to "…90" style;
websites and AI content are our own PLN prices. One place to change every number: the
tables below. Run: python3 redesign/sections/cennik_build.py  (build_v2.py runs it too).
"""
import html, pathlib

USD_PLN, EUR_PLN = 3.7, 4.25            # conversion used for the currency switch
CHEAPER = 0.90                           # vs atomify.ai


def nice(v):
    """Round to a price that ends in …90 / …50 (or …9 for small monthly sums)."""
    if v < 100:
        return max(9, round((v + 1) / 10) * 10 - 1)
    step = 50 if v < 1000 else 100 if v < 10000 else 1000
    return int(round((v + 10) / step) * step - 10)


def from_usd(their):
    usd = nice(their * CHEAPER)
    return {'pln': nice(usd * USD_PLN), 'eur': nice(usd * .92), 'usd': usd}


def from_pln(pln):
    return {'pln': pln, 'eur': nice(pln / EUR_PLN), 'usd': nice(pln / USD_PLN)}


# (title, subtitle, what's included, [(module, price dict | text, monthly?)])
CATS = [
    ('Asystenci AI', 'Agenci AI dla firmy', 'W cenie: scenariusze rozmów, podłączenie do wybranego kanału, testy na Twoich danych, uruchomienie i poprawki po przekazaniu. Dostępy zostają u Ciebie.', [
        ('Czat AI na stronie', from_usd(590)),
        ('Asystent AI w Telegramie', from_usd(690)),
        ('Asystent AI w WhatsAppie', from_usd(790)),
        ('Asystent AI w Instagramie lub Messengerze', from_usd(790)),
        ('Asystent AI do poczty przychodzącej', from_usd(890)),
        ('Asystent kwalifikujący leady', from_usd(990)),
        ('Asystent z bazą wiedzy firmy', from_usd(1200)),
        ('Asystent do dokumentów PDF i DOCX', from_usd(1500)),
        ('Wewnętrzny asystent zespołu', from_usd(1500)),
    ]),
    ('Automatyzacje', 'Integracje i procesy', 'W cenie: analiza procesu, budowa scenariusza, testy na Twoich danych, uruchomienie i poprawki po przekazaniu. Scenariusze i dostępy zostają u Ciebie.', [
        ('Prosta automatyzacja (n8n, Make, Zapier)', from_usd(300)),
        ('Powiadomienia w Telegramie lub e-mailem', from_usd(350)),
        ('Zgłoszenia ze strony do arkusza lub CRM', from_usd(490)),
        ('Automatyzacja Gmaila, Arkuszy i Dysku Google', from_usd(690)),
        ('Dokumenty z szablonu: umowy, oferty, faktury', from_usd(790)),
        ('Odpowiedzi i teksty generowane przez AI', from_usd(790)),
        ('Automatyczne publikowanie treści', from_usd(890)),
        ('Monitoring stron i zbieranie danych', from_usd(990)),
        ('Automatyzacja zamówień w sklepie', from_usd(1200)),
        ('Panel z raportami', from_usd(1200)),
        ('Pełna automatyzacja procesu firmy', from_usd(1800)),
    ]),
    ('CRM i sprzedaż', 'Wdrożenie i integracje', 'W cenie: analiza lejka, konfiguracja i integracje z wybranych modułów, testy na Twoich danych, przekazanie zespołowi i poprawki po przekazaniu.', [
        ('Audyt CRM i procesu sprzedaży', from_usd(150)),
        ('Prosty lejek sprzedaży w CRM', from_usd(390)),
        ('Integracja CRM z pocztą lub kalendarzem', from_usd(490)),
        ('Automatyczne zadania dla handlowców', from_usd(490)),
        ('Pola, etapy, tagi i źródła leadów', from_usd(690)),
        ('CRM na Google Sheets, Notion lub Airtable', from_usd(790)),
        ('Integracja strony z CRM', from_usd(790)),
        ('Integracja Telegrama, WhatsAppa lub Instagrama z CRM', from_usd(890)),
        ('Automatyczny przydział leadów', from_usd(890)),
        ('Integracja telefonii z CRM', from_usd(990)),
        ('Segmentacja klientów', from_usd(1200)),
        ('Program lojalnościowy z CRM', from_usd(1500)),
        ('CRM z botem i powiadomieniami', from_usd(2300)),
    ]),
    ('Aplikacje', 'Webowe, mobilne i panele', 'W cenie: analiza procesu i prototyp, budowa w modułach o stałej cenie, testy, uruchomienie i poprawki po przekazaniu. Kod i dostępy zostają u Ciebie.', [
        ('Prosta aplikacja — cały projekt (MVP)', from_usd(4300)),
        ('Analiza i prototyp', 'wycena indywidualna'),
        ('Dodatkowy moduł aplikacji', 'stała cena za moduł'),
        ('Utrzymanie i rozwój aplikacji', 'abonament miesięczny'),
    ]),
    ('Treści AI', 'Wideo, grafika, teksty', 'W cenie: scenariusz lub brief, produkcja, jedna runda poprawek i pliki w potrzebnych formatach.', [
        ('Film z lektorem AI (do 60 s)', from_pln(790)),
        ('Pakiet 4 rolek z lektorem i napisami', from_pln(1990)),
        ('Zdjęcia produktów bez tła (do 20 szt.)', from_pln(490)),
        ('Tłumaczenie strony na kolejny język', from_pln(690)),
    ]),
    ('Wsparcie', 'Utrzymanie i rozwój', 'W cenie: monitoring działających systemów, poprawki i rozwój w ramach wybranego planu.', [
        ('Audyt procesów firmy', from_usd(250)),
        ('Podstawowe wsparcie projektu', from_usd(90), True),
        ('Wsparcie i drobne poprawki', from_usd(250), True),
        ('Wsparcie i rozwój automatyzacji', from_usd(500), True),
        ('Opieka techniczna nad systemem firmy', from_usd(700), True),
    ]),
]

def fixed(pln):
    """A fixed website price from the original price list: no "od", you pay exactly this."""
    return {**from_pln(pln), 'fixed': True}


IND = 'wycena indywidualna'
# websites: the prices of the original price list (stałe ceny, bez „od”); newer services are quoted individually
WEB_CATS = [
    ('Strony i SEO', 'Cena stała — tyle płacisz', 'Ceny stałe, bez „od” i bez ukrytych kosztów. W cenie: projekt pod Twoją markę, wersja na telefon i publikacja na domenie. Landing page nawet w 2 dni robocze.', [
        ('Strona / landing (one page)', fixed(400)),
        ('Sklep internetowy', fixed(950)),
        ('SEO', fixed(400)),
        ('Płatności online: karta i BLIK', fixed(200)),
        ('Logo', fixed(100)),
        ('Branding — identyfikacja wizualna (logo w cenie)', fixed(400)),
        ('Wizytówki (druk)', fixed(200)),
    ]),
    ('Na wycenę', 'Zakres szyty na miarę', 'Te usługi zależą od liczby podstron, języków i zakresu, dlatego wyceniamy je po krótkiej rozmowie — za darmo i bez zobowiązań.', [
        ('Strona firmowa (wielostronicowa)', IND),
        ('Dodatkowa wersja językowa', IND),
        ('GEO: widoczność w odpowiedziach AI', IND),
        ('Profil Firmy w Google', IND),
        ('Opieka nad stroną', IND),
        ('Opieka SEO', IND),
    ]),
]

ICON_LIST = [  # simple stroke icons per category
    '<path d="M4 6.5A2.5 2.5 0 0 1 6.5 4h11A2.5 2.5 0 0 1 20 6.5v7a2.5 2.5 0 0 1-2.5 2.5H10l-4 3.5V16H6.5A2.5 2.5 0 0 1 4 13.5z"/><path d="M8.5 10h.01M12 10h.01M15.5 10h.01"/>',
    '<path d="M13 2.5 5 13.5h6.5l-1 8 8.5-11.5H12.5z"/>',
    '<path d="M4 5h16l-6.2 7.6V19l-3.6-1.8v-4.6z"/>',
    '<rect x="3.5" y="4" width="17" height="16" rx="3"/><path d="M3.5 9h17M9.5 9v11"/>',
    '<rect x="3" y="4.5" width="18" height="13" rx="2.5"/><path d="M8 21h8M12 17.5V21"/>',
    '<rect x="3.5" y="5" width="17" height="14" rx="3"/><path d="m10 9.5 4.5 2.5-4.5 2.5z"/>',
    '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.2 7.5 9.5 4.3-1.3 7.5-4.9 7.5-9.5V6z"/><path d="m8.6 12 2.4 2.4 4.5-4.9"/>',
]

ICON = dict(zip(['Asystenci AI', 'Automatyzacje', 'CRM i sprzedaż', 'Aplikacje', 'Strony i SEO', 'Treści AI', 'Wsparcie'], ICON_LIST))
ICON['Na wycenę'] = '<path d="M7 3.5h7.5L19 8v12.5H7z"/><path d="M14 3.5V8h5M10 12.5h6M10 16h4"/>'

e = lambda s: html.escape(s, quote=False)


def num_attrs(p):
    return f'data-pln="{p["pln"]}" data-eur="{p["eur"]}" data-usd="{p["usd"]}"'


def fmt_pln(v):
    return f'{v:,}'.replace(',', ' ')


def is_monthly(it):
    return len(it) > 2 and it[2]


def row(ci, mi, item):
    name, price = item[0], item[1]
    mid = f'pr-{ci}-{mi}'
    if isinstance(price, dict):
        per = '<span class="pr-per">/ mies.</span>' if is_monthly(item) else ''
        od = '' if price.get('fixed') else '<span class="pr-od">od</span> '
        val = (f'<span class="pr-val">{od}<b class="pr-n" {num_attrs(price)}>{fmt_pln(price["pln"])}</b>'
               f'<span class="pr-c" aria-hidden="true"> zł</span>{per}</span>')
        flags = (' data-monthly' if is_monthly(item) else '') + (' data-fixed' if price.get('fixed') else '')
        box = (f'<input type="checkbox" class="pr-chk" id="{mid}" {num_attrs(price)}{flags}>'
               f'<label for="{mid}"><span class="pr-box" aria-hidden="true"></span><span class="pr-name">{e(name)}</span>{val}</label>')
    else:
        box = (f'<input type="checkbox" class="pr-chk" id="{mid}" data-pln="0" data-eur="0" data-usd="0">'
               f'<label for="{mid}"><span class="pr-box" aria-hidden="true"></span><span class="pr-name">{e(name)}</span><span class="pr-val pr-txt">{e(price)}</span></label>')
    return f'<li class="pr-row">{box}</li>'


def card(ci, title, sub, items):
    monthly_p = [it[1] for it in items if isinstance(it[1], dict) and is_monthly(it)]
    once_p = [it[1] for it in items if isinstance(it[1], dict) and not is_monthly(it)]
    if not (monthly_p or once_p):
        val = f'<span class="pr-from pr-ftxt">{e(items[0][1])}</span>'
    else:
        monthly = len(monthly_p) >= len(once_p)            # e.g. support: mostly monthly plans
        pool = monthly_p if monthly else once_p
        low = min(pool, key=lambda p: p['pln']) if (monthly or pool[0].get('fixed')) else pool[0]
        per = '<span class="pr-per">/ mies.</span>' if monthly else ''
        val = (f'<span class="pr-from"><span class="pr-od">od</span> <b class="pr-n" {num_attrs(low)}>{fmt_pln(low["pln"])}</b>'
               f'<span class="pr-c" aria-hidden="true"> zł</span>{per}</span>')
    return (f'<a class="pr-card" href="#pr-g{ci}" data-reveal style="--i:{ci % 7}"><span class="pr-ic" aria-hidden="true"><svg viewBox="0 0 24 24">{ICON[title]}</svg></span>'
            f'<span class="pr-cnt">{len(items)}</span><b>{e(title)}</b><small>{e(sub)}</small>{val}</a>')


def group(ci, title, incl, items):
    rows = '\n'.join(row(ci, mi, it) for mi, it in enumerate(items))
    return (f'<div class="pr-group" id="pr-g{ci}" data-reveal><div class="pr-gh"><span class="pr-ic" aria-hidden="true"><svg viewBox="0 0 24 24">{ICON[title]}</svg></span>'
            f'<div><h3>{e(title)}</h3><p>{e(incl)}</p></div></div>\n<ul class="pr-list">\n{rows}\n</ul></div>')


PARTS = [  # (anchor, heading, lead, categories)
    ('ai', 'AI i <em>automatyzacje</em>', 'Każda usługa to osobny moduł z ceną startową („od”, netto). Zaznacz, czego potrzebujesz — suma liczy się sama. Ostateczną, stałą cenę podajemy na piśmie po krótkiej rozmowie.', CATS),
    ('strony', 'Strony <em>i SEO</em>', 'Zwykłe projekty bez automatyzacji. Ceny stałe: płacisz tyle, ile widzisz, bez ukrytych kosztów.', WEB_CATS),
]


def render_page():
    """The pricing page: one estimate builder with two parts (AI and websites) and one summary."""
    heads, groups, ci = [], [], 0
    for anchor, h, lead, cats in PARTS:
        cards = []
        for title, sub, incl, items in cats:
            cards.append(card(ci, title, sub, items))
            groups.append(group(ci, title, incl, items))
            ci += 1
        n = len(cats)
        m = 3 if n % 3 == 0 else 4 if n > 2 else 2
        heads.append(f'  <div class="pr-part" id="{anchor}">\n'
                     f'   <div class="pr-ph" data-reveal><h2 class="h2">{h}</h2><p class="lead">{lead}</p></div>\n'
                     f'   <div class="pr-cards" style="--n:{n};--m:{m}">\n' + '\n'.join(cards) + '\n   </div>\n  </div>')
    out = ('<section class="pr-sec" id="cennik" aria-label="Kalkulator wyceny">\n <div class="wrap">\n'
           '  <div class="pr-cur" role="group" aria-label="Waluta" data-reveal><button type="button" data-cur="pln" aria-pressed="true">PLN</button><button type="button" data-cur="eur" aria-pressed="false">EUR</button><button type="button" data-cur="usd" aria-pressed="false">USD</button></div>\n'
           + '\n'.join(heads) + '\n'
           '  <div class="pr-build" id="kalkulator">\n   <div class="pr-groups">\n' + '\n'.join(groups) + '\n   </div>\n'
           '   <aside class="pr-sum" id="pr-sum" aria-live="polite">\n    <div class="pr-sum-in">\n'
           '     <span class="pr-sum-h">Twoja wycena</span>\n'
           '     <p class="pr-empty">Zaznacz moduły z listy — tu zobaczysz sumę.</p>\n'
           '     <ul class="pr-picked"></ul>\n'
           '     <div class="pr-tot"><span>Razem jednorazowo</span><b><span class="pr-od">od</span> <span class="pr-total" data-v="0">0</span></b></div>\n'
           '     <div class="pr-tot pr-tot-m"><span>Miesięcznie</span><b><span class="pr-od">od</span> <span class="pr-mtotal" data-v="0">0</span> <span class="pr-per">/ mies.</span></b></div>\n'
           '     <a class="btn btn-blue pr-send" href="https://wa.me/48500864204" target="_blank" rel="noopener">Wyślij wycenę na WhatsApp <span class="arr">→</span></a>\n'
           '     <p class="pr-msg" hidden>Dzień dobry, chcę wycenę tych modułów:</p>\n'
           '     <p class="pr-note">Ceny stron i SEO są stałe. Ceny AI i automatyzacji są netto i orientacyjne („od”) — ostateczną cenę ustalamy po krótkiej rozmowie, za darmo i bez zobowiązań.</p>\n'
           '    </div>\n   </aside>\n  </div>\n'
           '  <div class="pr-bar" aria-hidden="true"><span class="pr-bar-n">0</span><span class="pr-bar-l">wybranych modułów</span><b><span class="pr-od">od</span> <span class="pr-bar-t">0</span></b><a href="#pr-sum" class="pr-bar-go">Zobacz wycenę</a></div>\n'
           ' </div>\n</section>\n')
    pathlib.Path(__file__).with_name('cennik.html').write_text(out, encoding='utf-8')


def lowest(cats):
    return min(it[1]['pln'] for _, _, _, items in cats for it in items if isinstance(it[1], dict) and not is_monthly(it))


def render_teaser():
    """Short pricing block for the home page and the websites page; the full price list lives on pricing/."""
    ai, web = fmt_pln(lowest(CATS)), fmt_pln(lowest(WEB_CATS))
    out = ('<section class="pt-sec" id="cennik">\n <div class="wrap">\n'
           '  <div class="sec-head center" data-reveal><span class="eyebrow">Cennik</span><h2 class="h2">Ceny <em>bez niespodzianek</em></h2><p class="lead">AI, automatyzacje, strony i SEO — wszystkie ceny w jednym miejscu, z kalkulatorem wyceny.</p></div>\n'
           '  <div class="pt-cards">\n'
           f'   <a class="pt-card" href="pricing/#ai" data-reveal style="--i:1"><span class="pt-k">AI i automatyzacje</span><span class="pt-v"><span class="pr-od">od</span> {ai} zł</span><span class="pt-s">Asystenci AI, automatyzacje, CRM, aplikacje i treści AI — moduły z ceną startową, netto.</span><span class="pt-go">Zobacz ceny AI <span aria-hidden="true">→</span></span></a>\n'
           f'   <a class="pt-card" href="pricing/#strony" data-reveal style="--i:2"><span class="pt-k">Strony i SEO</span><span class="pt-v"><span class="pr-od">od</span> {web} zł</span><span class="pt-s">Strona / landing 400 zł, sklep 950 zł, SEO 400 zł — ceny stałe, bez ukrytych kosztów.</span><span class="pt-go">Zobacz ceny stron <span aria-hidden="true">→</span></span></a>\n'
           '  </div>\n </div>\n</section>\n')
    pathlib.Path(__file__).with_name('cennik-teaser.html').write_text(out, encoding='utf-8')


def build():
    render_page()
    render_teaser()
    return CATS + WEB_CATS


if __name__ == '__main__':
    cats = build()
    for t, s, i, items in cats:
        print(t, [(it[0][:26], it[1] if isinstance(it[1], str) else it[1]['pln']) for it in items][:4])
