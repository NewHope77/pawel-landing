#!/usr/bin/env python3
"""Generates redesign/sections/branze.html (positions, connection paths and copy in one place)."""
import math, pathlib, html

OUT = pathlib.Path('/Users/pauls/claude-projects/personal-page/redesign/sections/branze.html')
R_IND, R_SOL = .9, .5          # ring radii as a fraction of the plane radius

# solution areas: order = tabs in #rozwiazania (index used by the tags)
SOL = ['Asystenci AI', 'Automatyzacje procesów', 'Dokumenty i finanse', 'CRM i sprzedaż',
       'Aplikacje i panele', 'Strony i sklepy', 'Treści i marketing AI']
SOL_MAP = ['Asystenci AI', 'Automatyzacje', 'Dokumenty', 'CRM i sprzedaż', 'Aplikacje', 'Strony i sklepy', 'Treści AI']
# ring slot of each solution (optimised so most links stay short): slot k -> solution number
SLOTS = [5, 6, 4, 1, 7, 2, 3]
SOL_OFF = 10.0

IC = {
 'bag':   '<path d="M5.5 8.5h13l-1 10.6a2 2 0 0 1-2 1.9h-7a2 2 0 0 1-2-1.9z"/><path d="M9 10V7a3 3 0 0 1 6 0v3"/>',
 'tool':  '<path d="M14.6 6.4a4.2 4.2 0 0 0 5 5.6l-8.4 8.4a2.2 2.2 0 0 1-3.1-3.1l8.4-8.4a4.2 4.2 0 0 0-1.9-2.5z"/><path d="M14.6 6.4 17 4"/>',
 'home':  '<path d="M3.5 11 12 4l8.5 7"/><path d="M5.5 9.6V20h13V9.6"/><path d="M10 20v-5.5h4V20"/>',
 'heart': '<path d="M12 19.5s-7.5-4.3-7.5-10A4.2 4.2 0 0 1 12 7a4.2 4.2 0 0 1 7.5 2.5c0 5.7-7.5 10-7.5 10z"/><path d="M7.5 12.5h2.6l1.3-2.2 2 4 1.2-1.8h1.9"/>',
 'food':  '<path d="M4 16.5h16"/><path d="M5.5 16.5a6.5 6.5 0 0 1 13 0"/><path d="M12 10V8"/><path d="M10.5 8h3"/><path d="M3.5 19.5h17"/>',
 'cap':   '<path d="M2.5 9.5 12 5l9.5 4.5L12 14z"/><path d="M6.5 11.6V16c1.5 1.4 3.5 2 5.5 2s4-.6 5.5-2v-4.4"/><path d="M21.5 9.5V15"/>',
 'law':   '<path d="M12 4.5V20"/><path d="M8.5 20h7"/><path d="M5 7.5h14"/><path d="M5 7.5 2.8 13a2.6 2.6 0 0 0 4.4 0z"/><path d="M19 7.5 16.8 13a2.6 2.6 0 0 0 4.4 0z"/>',
 'event': '<rect x="3.5" y="5.5" width="17" height="15" rx="2.6"/><path d="M3.5 10h17M8.5 3.5v4M15.5 3.5v4"/><path d="m12 12.4.95 1.9 2.1.3-1.5 1.5.35 2.1-1.9-1-1.9 1 .35-2.1-1.5-1.5 2.1-.3z"/>',
}
def icon(k, cls=''):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{IC[k]}</svg>'

IND = [
 dict(full='E-commerce i sklepy internetowe', map='E-commerce', chip='E-commerce', ic='bag', sol=[1, 2, 5, 6, 7],
      sum='Sklep, który sprzedaje, odpowiada klientom i realizuje zamówienia — także w nocy i w weekendy.',
      sc=['Asystent AI odpowiada klientom na pytania o produkty, dostawę i zwroty — na czacie w sklepie, w Messengerze i na Instagramie.',
          'Opłacone zamówienie samo trafia do realizacji: klient dostaje potwierdzenie i fakturę, a produkt cyfrowy — od razu na maila.',
          'AI przygotowuje opisy produktów, grafiki i tłumaczenia na kolejne rynki, a Ty tylko je zatwierdzasz.',
          'Panel pokazuje sprzedaż na żywo, a zamówienia bez płatności od razu trafiają do Ciebie jako alert na Telegramie.']),
 dict(full='Usługi lokalne (serwis, naprawy, montaż)', map='Usługi<br>lokalne', chip='Usługi lokalne', ic='tool', sol=[1, 2, 3, 4, 6],
      sum='Żadne zapytanie nie przepada — nawet gdy cały zespół jest u klientów.',
      sc=['Asystent AI przyjmuje zgłoszenie o każdej porze: opis usterki, adres, zdjęcia i dogodny termin.',
          'Zgłoszenie trafia do CRM, a technik dostaje na telefon powiadomienie z kompletem danych.',
          'Po wizycie system tworzy wycenę lub protokół z gotowego szablonu i wysyła go klientowi mailem.',
          'Strona z lokalnym SEO pomaga klientom z okolicy znaleźć Cię w Google i od razu napisać lub zadzwonić.']),
 dict(full='Nieruchomości i budownictwo', map='Nieruchomości<br>i budownictwo', chip='Nieruchomości', ic='home', sol=[1, 3, 4, 5],
      sum='Zapytania, oferty i dokumenty w jednym miejscu — żaden klient nie ginie po drodze.',
      sc=['Asystent AI odpowiada na pytania o oferty i umawia prezentacje lub spotkania w kalendarzu.',
          'Każde zapytanie ze strony, maila i social mediów trafia do CRM z opiekunem i przypomnieniem o kontakcie.',
          'Umowy, protokoły odbioru i zestawienia generują się z szablonów na podstawie danych z formularza.',
          'Panel inwestycji pokazuje etapy, terminy i dokumenty — w jednym miejscu dla zespołu i klienta.']),
 dict(full='Medycyna i beauty', map='Medycyna<br>i beauty', chip='Medycyna i beauty', ic='heart', sol=[1, 2, 4, 6, 7],
      sum='Klienci umawiają się sami, a recepcja ma więcej czasu dla osób na miejscu.',
      sc=['Asystent AI odpowiada na pytania o zabiegi, cennik i przygotowanie do wizyty — także po godzinach.',
          'Klient rezerwuje termin na stronie, a przed wizytą dostaje automatyczne przypomnienie.',
          'Po wizycie system wysyła zalecenia i prośbę o opinię, a stałym klientom przypomina o kolejnym terminie.',
          'AI przygotowuje grafiki i krótkie wideo do social mediów na podstawie Twoich usług i zdjęć.']),
 dict(full='Gastronomia i hotele', map='Gastronomia<br>i hotele', chip='Gastronomia i hotele', ic='food', sol=[1, 2, 6, 7],
      sum='Goście dostają odpowiedź od razu — i w swoim języku.',
      sc=['Asystent AI odpowiada gościom w ich języku: menu, godziny otwarcia, dojazd, parking i wolne terminy.',
          'Rezerwacje stolików i pokoi ze strony i z czatu trafiają do jednego kalendarza, a gość dostaje potwierdzenie.',
          'Po wizycie lub pobycie gość automatycznie dostaje podziękowanie i prośbę o opinię.',
          'AI tłumaczy menu, opisy pokoi i stronę na kolejne języki oraz przygotowuje posty z Twoich zdjęć.']),
 dict(full='Edukacja, kursy i szkolenia', map='Edukacja<br>i szkolenia', chip='Edukacja', ic='cap', sol=[1, 2, 3, 7],
      sum='Zapisy, płatności i materiały działają same — Ty skupiasz się na uczeniu.',
      sc=['Po opłaceniu kursu uczestnik od razu dostaje dostęp, materiały i fakturę.',
          'Asystent AI odpowiada kursantom na pytania na podstawie materiałów kursu — także w nocy.',
          'Certyfikaty i zaświadczenia generują się automatycznie z listy uczestników.',
          'Z jednego nagrania AI tworzy wersje w innych językach — z lektorem i napisami.']),
 dict(full='Prawo, księgowość i finanse', map='Prawo<br>i finanse', chip='Prawo i finanse', ic='law', sol=[1, 2, 3, 4],
      sum='Mniej przepisywania dokumentów, więcej czasu na sprawy klientów.',
      sc=['Nowy klient wypełnia formularz, a system zakłada mu kartę w CRM i wysyła listę potrzebnych dokumentów.',
          'Umowy, pełnomocnictwa i pisma generują się z szablonów na podstawie danych klienta.',
          'Dokumenty i faktury z maila trafiają do jednego miejsca — automatycznie opisane i posegregowane.',
          'Asystent AI odpowiada na pytania organizacyjne i przypomina klientom o terminach i brakujących dokumentach.']),
 dict(full='Organizacje, fundacje i wydarzenia', map='Fundacje<br>i wydarzenia', chip='Fundacje i wydarzenia', ic='event', sol=[2, 3, 5, 6, 7],
      sum='Zapisy, dokumenty i komunikacja z uczestnikami bez ręcznego przepisywania.',
      sc=['Strona wydarzenia przyjmuje zapisy: każdy trafia do arkusza, a uczestnik od razu dostaje potwierdzenie.',
          'Faktury, umowy i zestawienia generują się z szablonów — bez przepisywania danych.',
          'Aplikacja dla zespołu lub społeczności zbiera grafik, materiały i powiadomienia w jednym miejscu.',
          'AI przygotowuje materiały promocyjne, wideo i tłumaczenia na kilka języków.']),
]

def pol(r, a):           # plane coords, a = 0 at the back (top), clockwise
    t = math.radians(a); return r * math.sin(t), -r * math.cos(t)
def f(v): return f'{v:.3f}'.replace('-0.000', '0.000')

ind_ang = [i * 45.0 for i in range(8)]
sol_ang = {SLOTS[k]: SOL_OFF + k * 360 / 7 for k in range(7)}

# ---------- plane svg (units: plane radius = 100) ----------
def P(r, a): x, y = pol(r, a); return x * 100, y * 100
svg = []
for r in (100 * R_SOL, 100 * R_IND): svg.append(f'<circle class="br-rg" r="{r:.1f}"/>')
svg.append('<circle class="br-rg br-rg-d" r="68"/><circle class="br-rg br-rg-c" r="24"/>')
ticks = []
for k in range(72):
    a = k * 5; r0 = 93 if k % 9 == 0 else 95.5
    x0, y0 = P(r0 / 100, a); x1, y1 = P(.98, a); ticks.append(f'M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}')
svg.append(f'<path class="br-tk" d="{"".join(ticks)}"/>')
# spokes: solution -> core
sp = []
for s, a in sorted(sol_ang.items()):
    x0, y0 = P(R_SOL, a); x1, y1 = P(.25, a)
    sp.append(f'<path class="br-sp" data-s="{s}" d="M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}"/>')
svg.append('<g>' + ''.join(sp) + '</g>')
# links industry -> solution: quadratic curve, control point on the mid angle between both rings
lns, pls = [], []
for i, d in enumerate(IND):
    ai = ind_ang[i]
    for s in d['sol']:
        aS = sol_ang[s]; dd = ((aS - ai + 540) % 360) - 180; mid = ai + dd / 2
        x0, y0 = P(R_IND, ai); x1, y1 = P(R_SOL, aS); cx, cy = P((R_IND + R_SOL) / 2 * (1 + abs(dd) / 900), mid)
        path = f'M{x0:.1f} {y0:.1f}Q{cx:.1f} {cy:.1f} {x1:.1f} {y1:.1f}'
        lns.append(f'<path class="br-ln" data-i="{i}" d="{path}"/>')
        pls.append(f'<path class="br-pl" data-i="{i}" pathLength="100" d="{path}"/>')
svg.append('<g>' + ''.join(lns) + '</g>')

# ---------- shadows on the plane ----------
shadows = []
for i in range(8):
    x, y = pol(R_IND, ind_ang[i]); shadows.append(f'<i class="br-sh" data-i="{i}" style="--x:{f(x)};--y:{f(y)}"></i>')
for s, a in sorted(sol_ang.items()):
    x, y = pol(R_SOL, a); shadows.append(f'<i class="br-sh br-sh-s" style="--x:{f(x)};--y:{f(y)}"></i>')

# ---------- nodes ----------
nodes = ['<div class="br-n br-core" style="--x:0;--y:0"><span class="br-pill"><span class="br-orb"></span><span class="br-core-t">AI + automatyzacja</span></span></div>']
for s, a in sorted(sol_ang.items()):
    x, y = pol(R_SOL, a)
    nodes.append(f'<div class="br-n br-sol" data-s="{s}" style="--x:{f(x)};--y:{f(y)}"><i class="br-dot"></i><span class="br-pos"><span class="br-pill"><span class="br-lb">{html.escape(SOL_MAP[s-1])}</span></span></span></div>')
for i, d in enumerate(IND):
    x, y = pol(R_IND, ind_ang[i]); sel = ' is-sel' if i == 0 else ' is-dim'
    nodes.append(f'<button class="br-n br-ind{sel}" type="button" tabindex="-1" data-i="{i}" data-sol="{" ".join(map(str, d["sol"]))}" style="--x:{f(x)};--y:{f(y)}">'
                 f'<i class="br-stem"></i><i class="br-dot"></i><span class="br-pos"><span class="br-pill">{icon(d["ic"], "br-ic")}<span class="br-lb">{d["map"]}</span></span></span></button>')

chips = []
for i, d in enumerate(IND):
    on = i == 0
    chips.append(f'<button class="br-chip" type="button" role="tab" id="br-t{i+1}" aria-controls="br-p{i+1}" aria-selected="{"true" if on else "false"}"{"" if on else " tabindex=\"-1\""}>{html.escape(d["chip"])}</button>')

panes = []
for i, d in enumerate(IND):
    on = ' is-on' if i == 0 else ''
    lis = ''.join(f'<li style="--k:{k}"><span class="br-li-n" aria-hidden="true">{k+1}</span><span>{html.escape(t)}</span></li>' for k, t in enumerate(d['sc']))
    tags = ''.join(f'<a class="br-tag" href="#rozwiazania" data-s="{s}">{html.escape(SOL[s-1])}<span class="br-tag-ar" aria-hidden="true">↗</span></a>' for s in d['sol'])
    panes.append(f'''        <div class="br-pane{on}" role="tabpanel" id="br-p{i+1}" aria-labelledby="br-t{i+1}">
          <div class="br-ph"><span class="br-pic">{icon(d["ic"])}</span><span class="br-pn">{i+1:02d} <span>/ 08</span></span></div>
          <h3 class="br-pt">{html.escape(d["full"])}</h3>
          <p class="br-sum">{html.escape(d["sum"])}</p>
          <p class="br-lab">Co automatyzujemy</p>
          <ul class="br-list">{lis}</ul>
          <p class="br-lab">Rozwiązania</p>
          <div class="br-tags">{tags}</div>
        </div>''')

ROT_L = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.5 12a7.5 7.5 0 1 0 2.2-5.3"/><path d="M4.2 4.2v4.6h4.6"/></svg>'
ROT_R = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19.5 12a7.5 7.5 0 1 1-2.2-5.3"/><path d="M19.8 4.2v4.6h-4.6"/></svg>'

out = f'''<section class="br-sec" id="branze">
  <div class="wrap">
    <div class="sec-head center" data-reveal><span class="eyebrow">Branże</span><h2 class="h2">Mapa branż — <em>co zautomatyzujemy u&nbsp;Ciebie</em></h2><p class="lead">Siedem obszarów rozwiązań, które składamy w system dopasowany do Twojej branży. Kliknij branżę na mapie i zobacz, co możemy przejąć w Twojej firmie.</p></div>

    <div class="br-ui">
      <div class="br-left" data-reveal style="--i:1">
        <div class="br-map">
          <div class="br-stage" aria-hidden="true">
            <div class="br-floor"></div>
            <div class="br-slab"></div>
            <div class="br-plane">
              <div class="br-grid"></div>
              <i class="br-glow"></i><i class="br-rip"></i><i class="br-rip"></i>
              {''.join(shadows)}
              <svg class="br-svg" viewBox="-100 -100 200 200">{''.join(svg)}</svg>
              <svg class="br-svg br-svg-p" viewBox="-100 -100 200 200">{''.join(pls)}</svg>
            </div>
            <div class="br-world">
              {"""
              """.join(nodes)}
            </div>
          </div>
          <div class="br-bar">
            <p class="br-legend"><span class="br-lg-i">Branża</span><span class="br-lg-s">Rozwiązanie</span><span class="br-lg-c">AI + automatyzacja</span></p>
            <p class="br-hint">Przeciągnij, aby obrócić</p>
            <div class="br-rots"><button class="br-rot" type="button" data-d="1" aria-label="Obróć mapę w lewo">{ROT_L}</button><button class="br-rot" type="button" data-d="-1" aria-label="Obróć mapę w prawo">{ROT_R}</button></div>
          </div>
        </div>
        <div class="br-chips" role="tablist" aria-label="Branże">
          {"""
          """.join(chips)}
        </div>
      </div>

      <div class="br-panel" data-reveal style="--i:2">
        <div class="br-panes">
{chr(10).join(panes)}
        </div>
        <div class="br-foot"><a class="btn btn-blue" href="https://wa.me/48500864204" target="_blank" rel="noopener">Porozmawiajmy o Twojej branży <span class="arr">→</span></a></div>
      </div>
    </div>
  </div>
</section>
'''
OUT.write_text(out, encoding='utf-8')
print('wrote', OUT, len(out), 'chars,', len(lns), 'links')
