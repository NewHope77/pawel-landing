/* Offline answers for the pawelsweb.pl assistant: no server, no key, nothing leaves the browser.
 * The knowledge is the site itself, two pages in the visitor's language:
 *   home  (<lang>/)      AI and automation: solutions, case studies, industries, integrations, pricing modules, process, team, FAQ
 *   web   (<lang>/web/)  websites and SEO: services (detail windows), pricing, FAQ, process, portfolio
 * The page the visitor is on is read directly; the other one is fetched from the same site when the chat opens.
 * Buttons under the answers act on the page: open a tab, an FAQ entry, a detail window — or go to the other page and do it there.
 * Exposes window.pwOffline = { answer(text, lang), prepare() }. */
(function () {
  'use strict';
  var S = {
    pl: {
      hi: 'Dzień dobry. Czego szukasz — asystenta AI, automatyzacji, CRM, aplikacji czy strony? Mogę też podać ceny i terminy.',
      thanks: 'Proszę bardzo. Jeśli chcesz omówić swój projekt, napisz do nas — odpowiadamy w kilka godzin.',
      who: 'Jestem asystentem studia i odpowiadam na podstawie informacji z tej strony. W sprawach indywidualnych odpowie zespół — najszybciej na WhatsAppie lub Telegramie.',
      lead: 'Chętnie porozmawiamy o Twoim projekcie. Najszybciej na WhatsAppie lub Telegramie — odpowiadamy w ciągu kilku godzin w dni robocze. Możesz też napisać e-mail.',
      integYes: 'Tak — {x} jest wśród narzędzi, które podłączamy. Szczegóły, przykład i pytania znajdziesz na stronie integracji.',
      fallback: 'Tego nie znajdę na stronie. Zapytaj nas bezpośrednio — odpowiemy w kilka godzin.',
      sol: 'Wdrażamy rozwiązania w siedmiu obszarach:', cases: 'Oto kilka systemów, które zbudowaliśmy i utrzymujemy:', ind: 'Mamy gotowe scenariusze dla branż:',
      integ: 'Łączymy się z narzędziami, których już używasz, m.in.:', integTail: 'Napisz nazwę narzędzia, a powiem, co daje i jak je podłączamy.',
      price: 'Ceny startowe modułów:', priceTail: 'Ostateczną, stałą cenę podajemy na piśmie po krótkiej rozmowie.',
      fixedTail: 'To ceny stałe — płacisz tyle, ile widzisz, bez ukrytych kosztów.', indivTail: 'Tę usługę wyceniamy po krótkiej rozmowie — za darmo i bez zobowiązań.',
      webPrice: 'Ceny stron, sklepów i SEO:', webAlt: 'Strony, sklepy i SEO mają osobny cennik.', ws: 'Strony i SEO — co robimy:', works: 'Wybrane strony, które zrobiliśmy',
      process: 'Tak wygląda współpraca:', more: 'Więcej', lastQ: 'Pytanie ze strony:',
      wa: 'Dzień dobry, piszę ze strony pawelsweb.pl.',
      b: { wa: 'Napisz na WhatsApp', tg: 'Napisz na Telegramie', mail: 'Wyślij e-mail', show: 'Pokaż na stronie', price: 'Otwórz cennik', sol: 'Zobacz rozwiązania', cases: 'Zobacz wdrożenia', ind: 'Otwórz mapę branż', integ: 'Pokaż integracje', integOne: 'Szczegóły integracji', portfolio: 'Zobacz nasze strony',
           webPrice: 'Cennik stron', aiPrice: 'Cennik AI i automatyzacji', details: 'Szczegóły', ws: 'Zobacz usługi', works: 'Zobacz realizacje', team: 'Poznaj zespół', site: 'Otwórz stronę' }
    },
    en: {
      hi: 'Hello. What are you looking for — an AI assistant, automation, CRM, an app or a website? I can also tell you prices and timelines.',
      thanks: 'You are welcome. If you would like to discuss your project, message us — we reply within a few hours.',
      who: 'I am the studio assistant and I answer from the information on this website. For anything individual the team replies — fastest on WhatsApp or Telegram.',
      lead: 'We would be glad to discuss your project. The fastest way is WhatsApp or Telegram — we reply within a few hours on working days. You can also send an e-mail.',
      integYes: 'Yes — {x} is one of the tools we connect. The integration page has the details, an example and an FAQ.',
      fallback: 'I cannot find that on the website. Ask us directly — we will reply within a few hours.',
      sol: 'We deliver solutions in seven areas:', cases: 'A few systems we have built and maintain:', ind: 'We have ready scenarios for these industries:',
      integ: 'We connect with the tools you already use, including:', integTail: 'Type the name of a tool and I will tell you what it gives you and how we connect it.',
      price: 'Starting prices of the modules:', priceTail: 'We confirm the final, fixed price in writing after a short call.',
      fixedTail: 'These are fixed prices — you pay what you see, with no hidden costs.', indivTail: 'We price this after a short call — free and with no obligation.',
      webPrice: 'Website, shop and SEO prices:', webAlt: 'Websites, shops and SEO have a separate price list.', ws: 'Websites and SEO — what we do:', works: 'Some of the websites we have built',
      process: 'This is how we work:', more: 'More', lastQ: 'Question from the website:',
      wa: 'Hello, I am writing from pawelsweb.pl.',
      b: { wa: 'Message us on WhatsApp', tg: 'Message us on Telegram', mail: 'Send an e-mail', show: 'Show on the page', price: 'Open pricing', sol: 'See solutions', cases: 'See case studies', ind: 'Open the industry map', integ: 'Show integrations', integOne: 'Integration details', portfolio: 'See our websites',
           webPrice: 'Website pricing', aiPrice: 'AI and automation pricing', details: 'Details', ws: 'See services', works: 'See our work', team: 'Meet the team', site: 'Open the website' }
    },
    uk: {
      hi: 'Вітаємо. Що вас цікавить — AI-асистент, автоматизація, CRM, застосунок чи сайт? Можу також підказати ціни й терміни.',
      thanks: 'Будь ласка. Якщо хочете обговорити свій проєкт, напишіть нам — відповідаємо за кілька годин.',
      who: 'Я асистент студії й відповідаю на основі інформації з цього сайту. Щодо індивідуальних питань відповість команда — найшвидше у WhatsApp або Telegram.',
      lead: 'Залюбки обговоримо ваш проєкт. Найшвидше — у WhatsApp або Telegram: відповідаємо протягом кількох годин у робочі дні. Можна також написати e-mail.',
      integYes: 'Так — {x} є серед інструментів, які ми підключаємо. Подробиці, приклад і відповіді на питання — на сторінці інтеграції.',
      fallback: 'Цього на сайті я не знайду. Запитайте нас напряму — відповімо за кілька годин.',
      sol: 'Ми впроваджуємо рішення в семи напрямах:', cases: 'Кілька систем, які ми створили й підтримуємо:', ind: 'Маємо готові сценарії для галузей:',
      integ: 'Підключаємося до інструментів, якими ви вже користуєтеся, зокрема:', integTail: 'Напишіть назву інструмента — розповім, що він дає і як ми його підключаємо.',
      price: 'Стартові ціни модулів:', priceTail: 'Остаточну фіксовану ціну називаємо письмово після короткої розмови.',
      fixedTail: 'Це фіксовані ціни — ви платите стільки, скільки бачите, без прихованих витрат.', indivTail: 'Цю послугу оцінюємо після короткої розмови — безкоштовно й без зобов’язань.',
      webPrice: 'Ціни на сайти, магазини й SEO:', webAlt: 'Сайти, магазини й SEO мають окремий прайс.', ws: 'Сайти й SEO — що ми робимо:', works: 'Деякі сайти, які ми зробили',
      process: 'Так виглядає співпраця:', more: 'Більше', lastQ: 'Питання з сайту:',
      wa: 'Добрий день, пишу із сайту pawelsweb.pl.',
      b: { wa: 'Написати у WhatsApp', tg: 'Написати в Telegram', mail: 'Надіслати e-mail', show: 'Показати на сторінці', price: 'Відкрити ціни', sol: 'Переглянути рішення', cases: 'Переглянути кейси', ind: 'Відкрити карту галузей', integ: 'Показати інтеграції', integOne: 'Деталі інтеграції', portfolio: 'Переглянути наші сайти',
           webPrice: 'Ціни на сайти', aiPrice: 'Ціни на AI й автоматизацію', details: 'Детальніше', ws: 'Переглянути послуги', works: 'Переглянути роботи', team: 'Команда', site: 'Відкрити сайт' }
    }
  };

  // ---------- text helpers ----------
  var STOP = {};
  ('jak jaki jaka jakie jakiej czy ile dla oraz ten tak nie sie mnie mam macie jest sa moze mozna mozecie chce chcialbym prosze pan pani wasz wasze wasza twoj moj co gdzie kiedy bardzo jeszcze juz takze tez the and for you your with what how does can are is was have has our about any some there this that will would could please want need tell me ' +
   'як яка яке які чи для але так мені ви вас ваш ваша ваше що де коли дуже вже також теж хочу можна можете будь ласка про ' +
   'robicie robic robisz zrobicie zrobic zrobi zrobia build make create робите робити зробите зробити').split(' ').forEach(function (w) { STOP[w] = 1; });
  var PL = { 'ą': 'a', 'ć': 'c', 'ę': 'e', 'ł': 'l', 'ń': 'n', 'ó': 'o', 'ś': 's', 'ź': 'z', 'ż': 'z' };
  function norm(s) {   // Polish letters -> ASCII; Cyrillic stays as it is (й, ї, є matter in Ukrainian)
    return String(s || '').toLowerCase().replace(/[ąćęłńóśźż]/g, function (c) { return PL[c]; })
      .replace(/[’'ʼ`]/g, '').replace(/[^0-9a-zЀ-ӿ\s]/g, ' ').replace(/\s+/g, ' ').trim();
  }
  function toks(s) {
    var out = [];
    norm(s).split(' ').forEach(function (w) { if (w.length > 2 && !STOP[w]) out.push(w.slice(0, 5)); });
    return out;
  }
  function set(arr) { var o = {}; arr.forEach(function (x) { o[x] = 1; }); return o; }
  function txt(el, keepHidden) {   // visible text of an element or a template's content (decorative scenes are aria-hidden and skipped)
    if (!el) return '';
    var c = el.cloneNode(true);
    if (!keepHidden) [].forEach.call(c.querySelectorAll('[aria-hidden="true"],[hidden],svg,script,style,input,template'), function (n) { n.remove(); });
    return c.textContent.replace(/\s+/g, ' ').trim();
  }
  function qa(sel, root) { return [].slice.call((root || document).querySelectorAll(sel)); }
  function cut(s, n) { return s.length > n ? s.slice(0, n - 1).replace(/\s+\S*$/, '') + '…' : s; }
  var keyN = 0;
  function ref(el) { if (!el) return null; if (!el.getAttribute('data-pwa-k')) el.setAttribute('data-pwa-k', 'k' + (keyN++)); return '[data-pwa-k="' + el.getAttribute('data-pwa-k') + '"]'; }

  // ---------- the two pages ----------
  var LANG = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase();
  if (LANG === 'ua') LANG = 'uk';
  var BASE = { pl: '/pl/', uk: '/ua/', en: '/' }[LANG] || '/';
  var URLS = { home: BASE, web: BASE + 'web/', pricing: BASE + 'pricing/' };
  var PAGES = ['home', 'web', 'pricing'];
  var HERE = document.getElementById('uslugi') ? 'web' : document.getElementById('rozwiazania') ? 'home' : document.querySelector('#cennik .pr-build') ? 'pricing' : '';
  var SRC = {};
  if (HERE) SRC[HERE] = document;
  var docs = null, over = null, loading = null;
  function prepare() {   // fetch the other page once (same origin, nothing personal is sent)
    if (loading) return loading;
    if (!window.fetch || !window.DOMParser) return (loading = Promise.resolve());
    loading = Promise.all(PAGES.filter(function (n) { return !SRC[n]; }).map(function (n) {
      return fetch(URLS[n], { credentials: 'same-origin' }).then(function (r) { return r.ok ? r.text() : ''; }).then(function (h) {
        if (h && /id="(cennik|uslugi|rozwiazania)"/.test(h)) { SRC[n] = new DOMParser().parseFromString(h, 'text/html'); docs = null; }
      }).catch(function () {});
    }));
    return loading;
  }
  // the price calculator can switch currency: read the prices again after that
  document.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('[data-cur]')) docs = null; }, true);

  // an action on an element of page `src`: in place on this page, otherwise a link to that page that finishes the job there
  function A(src, o) {
    var D = SRC[src], local = D === document, r = { t: o.t, sec: o.sec, id: o.id };
    if (o.el) { if (local) r.sel = ref(o.el); else if (o.sel) { r.sel = o.sel; r.i = qa(o.sel, D).indexOf(o.el); } }
    else if (o.sel) r.sel = o.sel;
    if (o.tab) { if (local) r.tab = ref(o.tab); else { r.tab = o.tabSel; r.ti = qa(o.tabSel, D).indexOf(o.tab); } }
    if (local) return r;
    return { t: 'link', href: URLS[src] + (o.sec || ''), then: (r.sel || r.id || r.tab) ? r : null };
  }
  function secAct(src, sec, label) { var a = A(src, { t: 'el', sel: sec, sec: sec }); a.label = label; return a; }

  // ---------- the pages as a small knowledge base ----------
  var SYN = [
    [/commerce|sklep|shop|магазин/, 'sklep sklepy ecommerce allegro shopify woocommerce produkt produkty sprzedaz online shop store products магазин товари продаж'],
    [/uslug|serwis|napraw|service|repair|послуг|ремонт/, 'serwis naprawa naprawy montaz instalacja hydraulik elektryk warsztat mechanik klimatyzacja sprzatanie przeprowadzki repair plumber electrician cleaning moving ремонт монтаж сантехнік електрик клінінг переїзд'],
    [/nieruchom|budow|estate|construct|нерухом|будів/, 'nieruchomosci agencja deweloper budowa mieszkania domy wynajem real estate agency developer construction rent нерухомість агенція забудовник будівництво оренда квартири'],
    [/medyc|beauty|медиц|краса/, 'salon kosmetyczny kosmetyka fryzjer barber gabinet klinika dentysta stomatolog lekarz fizjoterapia spa masaz zabiegi beauty clinic dentist doctor salon cosmetic салон косметолог перукар клініка стоматолог лікар масаж'],
    [/gastro|hotel|restaur|ресторан|готел/, 'restauracja kawiarnia pizzeria bar hotel pensjonat apartamenty catering restaurant cafe guesthouse ресторан кафе піцерія готель хостел кейтеринг'],
    [/eduk|kurs|szkol|educat|course|освіт|курс/, 'szkola kursy szkolenia korepetycje jezykowa trener coach webinar school courses training tutor школа курси навчання тренер репетитор'],
    [/prawo|ksiegow|finans|law|account|право|бухгалт/, 'kancelaria prawnik adwokat radca ksiegowa ksiegowosc biuro rachunkowe doradca podatkowy law firm lawyer accountant accounting юрист адвокат бухгалтер бухгалтерія'],
    [/organiz|fundac|wydarz|event|nonprofit|організац|фонд|подій/, 'fundacja stowarzyszenie kosciol parafia konferencja wydarzenie event charity church conference фонд церква конференція захід громадська']
  ];
  function add(d) {
    var extra = '';
    if (d.k === 'ind') SYN.forEach(function (x) { if (x[0].test(norm(d.title))) extra += ' ' + x[1]; });
    d.tt = set(toks(d.title + extra)); d.xt = set(toks(d.title + ' ' + (d.text || '') + (d.more || '') + extra)); docs.push(d);
  }
  function tplOf(D, id) { var t = id && D.getElementById(id); return t && t.content ? t.content : null; }
  // prices in the currency the visitor chose in the site's calculator (same rule and format as the site: localStorage pw-cur, EN defaults to EUR)
  var CUR = { pln: 'PLN', eur: 'EUR', usd: 'USD' };
  function curNow() { var c = LANG === 'en' ? 'eur' : 'pln'; try { var x = localStorage.getItem('pw-cur'); if (CUR[x]) c = x; } catch (e) {} return c; }
  function fmt(v, cur) {
    var grp = function (s) { return String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, s); };
    if (cur !== 'pln') { try { return new Intl.NumberFormat({ en: 'en-GB', pl: 'pl-PL', uk: 'uk-UA' }[LANG] || 'pl-PL', { style: 'currency', currency: CUR[cur], maximumFractionDigits: 0 }).format(v).replace(/\s/g, ' '); } catch (e) { return grp(' ') + ' ' + CUR[cur]; } }
    return LANG === 'en' ? grp(',') + ' PLN' : grp(' ') + (LANG === 'uk' ? ' зл' : ' zł');
  }
  function money(box) {   // "od 1 990 zł / mies." as the calculator shows it
    if (!box) return '';
    var n = box.querySelector('.pr-n'), c = box.querySelector('.pr-c'), od = box.querySelector('.pr-od'), per = box.querySelector('.pr-per');
    if (!n) return box.textContent.replace(/\s+/g, ' ').trim();
    var cur = curNow(), v = parseFloat(n.getAttribute('data-' + cur)), num;
    if (!isNaN(v)) num = fmt(v, cur);
    else {
      num = n.textContent.replace(/\s+/g, ' ').trim().replace(/(\d)(?=(\d{3})+(?!\d))/g, '$1 ');
      if (!/[€$]|PLN|EUR|USD|zł|зл/.test(num) && c) num += ' ' + c.textContent.trim();
    }
    return ((od ? od.textContent.trim() + ' ' : '') + num + (per ? ' ' + per.textContent.trim() : '')).trim();
  }
  var LBL = {};
  function build() {
    docs = []; over = { sol: [], cases: [], ind: [], integ: [], team: [], ws: [], works: [], price: { ai: [], web: [] } };
    PAGES.forEach(function (src) { if (SRC[src]) extract(SRC[src], src, src === 'web' ? 'web' : 'ai'); });
  }
  function extract(D, src, area) {
    var mk = function (d) { d.src = src; d.area = d.area || area; add(d); };
    var more = D.querySelector('.dt-more'); if (more && !LBL.details) LBL.details = txt(more);
    qa('#faq details, #faq-www details', D).forEach(function (d) {
      var q = txt(d.querySelector('summary')), a = txt(d.querySelector('.q-a')) || txt(d).replace(q, '').trim(), sec = d.closest('section');
      var ss = '#' + (sec && sec.id || 'faq');
      if (q && a) mk({ k: 'faq', title: q, text: a, body: a, act: A(src, { t: 'faq', el: d, sel: ss + ' details', sec: ss }) });
    });
    var TAB = '#rozwiazania [role="tab"]';
    qa(TAB, D).forEach(function (tab) {
      var panel = D.getElementById(tab.getAttribute('aria-controls') || ''), title = txt(tab.querySelector('.sol-tab-t')) || txt(tab), sub = txt(tab.querySelector('.sol-tab-s'));
      var cards = panel ? qa('.sol-card', panel) : [];
      var names = cards.map(function (c) { return txt(c.querySelector('h3')); });
      over.sol.push(title);
      mk({ k: 'sol', title: title, text: sub + ' ' + names.join(' '), body: title + (sub ? ' — ' + sub : '') + '.\n• ' + names.join('\n• '), act: A(src, { t: 'tab', el: tab, sel: TAB, sec: '#rozwiazania' }) });
      cards.forEach(function (c) {
        var h = txt(c.querySelector('h3')), p = qa('p', c).map(function (x) { return txt(x); }).join('\n'), det = c.getAttribute('data-detail');
        var t = tplOf(D, det), lead = t ? txt(t.querySelector('.dt-lead')) : '';
        mk({ k: 'card', title: h, text: p + ' ' + title, more: t ? ' ' + txt(t) : '', body: h + ' — ' + (lead || p),
          act: det ? A(src, { t: 'detail', id: det, el: c, sel: '#rozwiazania .sol-card', tab: tab, tabSel: TAB, sec: '#rozwiazania' }) : A(src, { t: 'tab', el: tab, sel: TAB, sec: '#rozwiazania' }) });
      });
    });
    qa('#wdrozenia .cs-card', D).forEach(function (c) {
      var h = txt(c.querySelector('h3')), tag = txt(c.querySelector('.cs-tag')), det = c.getAttribute('data-detail');
      var dl = qa('dt', c).map(function (dt) { return txt(dt) + ': ' + txt(dt.nextElementSibling); });
      var sum = qa('p', c).map(function (x) { return txt(x); }).filter(function (x) { return x.length > 30; })[0] || '';
      over.cases.push(h);
      mk({ k: 'case', title: h + ' ' + tag, text: sum + ' ' + dl.join(' '), more: det && tplOf(D, det) ? ' ' + txt(tplOf(D, det)) : '', body: h + (tag ? ' (' + tag + ')' : '') + '\n' + (sum ? sum + '\n' : '') + dl.join('\n'),
        act: A(src, det ? { t: 'detail', id: det, el: c, sel: '#wdrozenia .cs-card', sec: '#wdrozenia' } : { t: 'el', el: c, sel: '#wdrozenia .cs-card', sec: '#wdrozenia' }) });
    });
    var BTAB = '#branze [role="tab"]';
    qa(BTAB, D).forEach(function (ch) {
      var p = D.getElementById(ch.getAttribute('aria-controls') || '');
      if (!p) return;
      var h = txt(p.querySelector('h3')) || txt(ch), sum = txt(p.querySelector('.br-sum')), items = qa('.br-list li', p).map(function (x) { return txt(x); });
      over.ind.push(h);
      mk({ k: 'ind', title: h + ' ' + txt(ch), text: sum + ' ' + items.join(' '), body: h + '\n' + sum + '\n• ' + items.join('\n• '), act: A(src, { t: 'tab', el: ch, sel: BTAB, sec: '#branze' }) });
    });
    var TILE = '#integracje .int-cell .int-tile';
    qa('article.int-art', D).forEach(function (a) {
      var app = a.getAttribute('data-app'), name = txt(a.querySelector('h3')), what = txt(a.querySelector('.int-what'));
      var ben = qa('.int-ben li', a).map(function (x) { return txt(x); }), time = txt(a.querySelector('.int-time'));
      var tile = D.querySelector('#integracje .int-cell[data-app="' + app + '"] .int-tile');
      over.integ.push(name);
      mk({ k: 'int', name: name, title: name + ' ' + txt(a.querySelector('.int-cat')), text: what + ' ' + ben.join(' '), body: name + ' — ' + what + (ben.length ? '\n• ' + ben.slice(0, 3).join('\n• ') : '') + (time ? '\n' + time : ''),
        act: tile ? A(src, { t: 'click', el: tile, sel: TILE, sec: '#integracje' }) : A(src, { t: 'el', sel: '#integracje', sec: '#integracje' }), brand: norm(name) });
    });
    if (!D.querySelector('article.int-art')) qa('#integracje .int-cell', D).forEach(function (cell) {
      var a = cell.querySelector('a.int-tile[href]'), name = txt(cell.querySelector('.int-nm')) || cell.getAttribute('data-app');
      if (!a || !name) return;
      var chip = D.querySelector('#integracje .int-chip[data-f="' + cell.getAttribute('data-cat') + '"]');
      over.integ.push(name);
      mk({ k: 'int', name: name, title: name + ' ' + txt(chip), text: '', body: name, page: a.getAttribute('href'), act: { t: 'link', href: a.getAttribute('href') }, brand: norm(name) });
    });
    // prices: the calculator on the pricing page; its parts #ai (AI and automation) and #strony (websites and SEO)
    var partOf = function (el) { var pp = el && el.closest('.pr-part'); return pp ? { area: pp.id === 'strony' ? 'web' : 'ai', sec: '#' + pp.id } : { area: area, sec: '#cennik' }; };
    var cards = qa('#cennik .pr-card', D);
    cards.forEach(function (c) { over.price[partOf(c).area].push(txt(c.querySelector('b')) + ' — ' + money(c.querySelector('.pr-from'))); });
    qa('#cennik .pr-group', D).forEach(function (g, gi) {
      var card = (g.id && D.querySelector('#cennik .pr-card[href="#' + g.id + '"]')) || cards[gi], part = partOf(card);
      var gh = txt(g.querySelector('h3')), gp = txt(g.querySelector('.pr-gh p')), rows = [], names = [], ga = A(src, { t: 'el', el: g, sel: '#cennik .pr-group', sec: part.sec });
      qa('.pr-row', g).forEach(function (r) {
        var name = txt(r.querySelector('.pr-name')), val = money(r.querySelector('.pr-val'));
        if (!name) return;
        rows.push(name + ' — ' + val); names.push(name);
        mk({ k: 'price', area: part.area, title: name, text: gh, body: name + ' — ' + val + (/\.$/.test(val) ? '' : '.'), act: ga });
      });
      var from = card ? money(card.querySelector('.pr-from')) : '', cn = card ? txt(card.querySelector('b')) : '';
      mk({ k: 'pcat', area: part.area, title: gh + ' ' + cn + ' ' + (card ? txt(card.querySelector('small')) : ''), text: rows.join(' ') + ' ' + gp, names: names, head: cn || gh,
        body: (cn || gh) + (from ? ' — ' + from : '') + '.\n• ' + rows.slice(0, 8).join('\n• '), act: ga });
    });
    var steps = qa('#proces .tl-step, #proces .pc-step', D).map(function (s) { return txt(s.querySelector('h3')) + ' — ' + txt(s.querySelector('p')); });
    if (steps.length) mk({ k: 'proc', title: txt(D.querySelector('#proces h2')), text: steps.join(' '), body: '', steps: steps, act: A(src, { t: 'el', sel: '#proces', sec: '#proces' }) });
    var team = D.querySelector('#zespol');
    if (team) {
      over.teamHead = txt(team.querySelector('h2')); over.teamLead = txt(team.querySelector('.lead'));
      qa('.zs-card', team).forEach(function (c) {
        var h = txt(c.querySelector('h3')), p = txt(c.querySelector('p')), det = c.getAttribute('data-detail');
        over.team.push(h);
        mk({ k: 'team', title: h, text: p, more: det && tplOf(D, det) ? ' ' + txt(tplOf(D, det)) : '', body: h + ' — ' + p,
          act: A(src, det ? { t: 'detail', id: det, el: c, sel: '#zespol .zs-card', sec: '#zespol' } : { t: 'el', sel: '#zespol', sec: '#zespol' }) });
      });
    }
    var about = qa('#omnie .about-txt p', D).map(function (p) { return txt(p); });
    if (about.length) mk({ k: 'about', title: txt(D.querySelector('#omnie h2')) + ' ' + txt(D.querySelector('#omnie .eyebrow')), text: about.join(' '), body: about.slice(0, 3).join('\n'), act: A(src, { t: 'el', sel: '#omnie', sec: '#omnie' }) });
    // websites and SEO
    qa('#uslugi .ws-c', D).forEach(function (c) {
      var h = txt(c.querySelector('h3')), p = txt(c.querySelector('p')), tag = txt(c.querySelector('.ws-tag')), det = c.getAttribute('data-detail'), t = tplOf(D, det);
      var price = (t && txt(t.querySelector('.dt-price'))) || txt(c.querySelector('.ws-price')), short = txt(c.querySelector('.ws-price'));
      // the cards show PLN; when the visitor picked EUR/USD in the calculator, show the same service's price from the calculator
      var cur = curNow(), ht = set(toks(h)), rowsAll = qa('#cennik .pr-row', SRC.pricing || D);
      if (cur !== 'pln') qa('b', (t && t.querySelector('.dt-price')) || c.querySelector('.ws-price') || c).forEach(function (pb) {
        var plnV = parseInt(pb.textContent.replace(/\D/g, ''), 10); if (isNaN(plnV)) return;
        var row = rowsAll.filter(function (r) {
          var n = r.querySelector('.pr-n'); return n && +n.getAttribute('data-pln') === plnV && toks(txt(r.querySelector('.pr-name'))).some(function (w) { return ht[w]; });
        })[0];
        var nv = row ? parseFloat(row.querySelector('.pr-n').getAttribute('data-' + cur)) : NaN, was = txt(pb);
        if (!isNaN(nv)) { price = price.replace(was, fmt(nv, cur)); short = short.replace(was, fmt(nv, cur)); }
      });
      var lead = t ? txt(t.querySelector('.dt-lead')) : '', lis = t ? qa('.dt-list li', t).map(function (x) { return txt(x); }).slice(0, 3) : [];
      var tags = t ? qa('.dt-tags span', t).map(function (x) { return txt(x); }) : [];
      over.ws.push(h + ' — ' + short);
      mk({ k: 'ws', title: h + ' ' + tag, text: p, more: t ? ' ' + txt(t) : '',
        body: h + (price ? ' — ' + price : '') + (tag ? ' (' + tag + ')' : '') + '\n' + (lead || p) + (lis.length ? '\n• ' + lis.join('\n• ') : '') + (tags.length ? '\n' + tags.join(' · ') : ''),
        act: A(src, det ? { t: 'detail', id: det, el: c, sel: '#uslugi .ws-c', sec: '#uslugi' } : { t: 'el', el: c, sel: '#uslugi .ws-c', sec: '#uslugi' }) });
    });
    var rc = D.querySelector('#realizacje .rail-count');
    if (rc) over.worksN = txt(rc);
    qa('#realizacje .w-card', D).forEach(function (c) {
      var h = txt(c.querySelector('h3')), kind = txt(c.querySelector('.w-cap span')), fr = c.querySelector('a.w-frame');
      var desc = fr ? (fr.getAttribute('aria-label') || '').split(' — ').slice(1).join(' — ') : '';
      over.works.push(h + (kind ? ' — ' + kind : ''));
      mk({ k: 'work', title: h + ' ' + kind, text: desc, body: h + (kind ? ' (' + kind + ')' : '') + (desc ? '\n' + desc : ''), act: fr ? { t: 'out', href: fr.getAttribute('href') } : null });
    });
    var st = D.querySelector('#strony');
    if (st && !SRC.web) mk({ k: 'sites', title: txt(st.querySelector('h2')), text: txt(st.querySelector('.lead')), body: txt(st.querySelector('h2')) + '\n' + txt(st.querySelector('.lead')), act: { t: 'link', href: URLS.web } });
  }

  // ---------- intents (any of the three languages, matched on norm()'d text) ----------
  var R = {
    hi: /^(czesc|dzien dobry|witam|hej|hello|hi|hey|good (morning|afternoon|evening)|привіт|вітаю|добрий день|доброго дня|добрий вечір)\b[\s!.]*$/,
    thanks: /^(dzieki|dziekuje|dziekuje bardzo|thanks|thank you|thx|дякую|дякую вам|спасибі)\b/,
    who: /(kim jestes|czy jestes (bot|czlowiek|ai)|who are you|are you (a )?(bot|human|real|ai)|хто ти|хто ви|ти бот|ви бот)/,
    lead: /(kontakt|zadzwon|omowic|omowmy|porozmawiac|discuss|обговор|поговорити|umowic|spotkan|konsultac|wycen|zamowic|zamawiam|zlecic|chce wspolpracowac|z czlowiekiem|konsultant|contact|call me|give me a call|meeting|consultation|quote|estimate|proposal|hire you|work with you|talk to (a )?(human|person)|real person|контакт|зателефон|подзвон|зустріч|консультац|кошторис|прорахун|замовити|співпрац|з людиною|консультант|менеджер)/,
    price: /(ile kosztuj|koszt|cena|ceny|cenn|budzet|price|pricing|cost|how much|budget|fee|скільки коштує|вартість|ціна|ціни|бюджет|прайс|коштує)/,
    sol: /(co robicie|czym sie zajmujecie|jakie rozwiazania|uslug|ofer(ta|ujecie)|what do you (do|offer)|services|solutions|що ви робите|чим займаєтесь|які рішення|послуг|рішення)/,
    cases: /(wdrozen(?!iu|ie)|case|realizac|portfoli|przyklad|zrobiliscie|projekt(y|ow) (macie|zrobili)|examples|case stud|what have you built|you (have )?(made|built|done|created)|your (work|projects|portfolio|websites)|кейс|приклад|ви зробили|ви створили|впровадженн|портфоліо|ваші роботи|ваші сайти)/,
    ind: /(branz|sektor|industry|industries|sector|my business is|галуз|сфер|бізнес у)/,
    integ: /(integrac|integrat|integruj|polacz|connect|narzedz|tools|apps|інтеграц|підключ|інструмент|сервіс)/,
    proc: /(jak wyglada wspolprac|jak wspolpracujecie|wspolpraca|proces|etap|krok|how does it work|how do you work|process|steps|як працює|як ви працюєте|співпраця|процес|етап)/,
    time: /(jak szybko|ile trwa|jak dlugo|termin|kiedy (bedzie )?gotow|how (fast|long|soon|quickly)|timeline|deadline|turnaround|як швидко|скільки триває|скільки часу|термін|коли буде)/,
    after: /(po wdrozeniu|po uruchomieniu|po starcie|po publikacji|after (the )?(launch|go live|implementation|publication)|support after|wsparci|opiek|maintenance|після запуску|після впровадження|після публікації|підтримк|супровід)/,
    team: /(zespol|kto (pracuje|robi|zrobi)|specjalis|your team|the team|who (will )?(work|build|do)|specialist|команд|хто (працює|робить|зробить)|спеціаліст)/,
    // websites and SEO vs AI and automation (Cyrillic: no \b, it does not work with Cyrillic letters)
    web: /(stron|witryn|landing|one ?page|wizytowk|sklep|commerce|\bseo\b|\bgeo\b|pozycjon|widocznosc|wordpress|domen|hosting|\blogo|identyfikac|jezykow|tlumacz|\bblik\b|platnosc|website|webpage|web ?site|\bsite\b|online (shop|store)|\bshop\b|\bstore\b|search engine|visibility|domain|branding|language version|online payment|(w|in) google|google (maps|business|search)|mapy google|profil firmy|сайт|лендінг|лендинг|магазин|сео|seo|geo|домен|хостинг|логотип|мовн\S* верс|видимість|в google|у google|в гугл|у гугл)/,
    ai: /(asystent|assistant|chat|czat|(^|\s)bot|(^|\s)ai(\s|$)|sztuczn|automatyz|automat|\bcrm\b|integrac|integrat|aplikac|\bapps?\b|agent|асистент|(^|\s)чат|(^|\s)бот|автоматиз|crm|застосун|інтеграц|агент|штучн)/
  };
  var GENERIC = /(stron\S*|witryn\S*|internetow\S*|online|websites?|web ?sites?|webpages?|sites?|сайт\S*|інтернет|интернет)/g;   // "a website" says nothing about which service

  var ctx = { web: false, webQ: false };
  function score(q, d) {
    var s = 0, t = toks(q);
    t.forEach(function (w) { if (d.tt[w]) s += 3; else if (d.xt[w]) s += 1; });
    if (d.brand && norm(q).indexOf(d.brand) >= 0) s += 6;
    if (s && d.area) s += d.area === 'web' ? (ctx.webQ ? 2 : ctx.web ? 1 : 0) : (!ctx.web ? 1 : 0);
    return s;
  }
  function best(q, kinds, min, area) {
    var top = null, sc = 0;
    docs.forEach(function (d) { if (kinds && kinds.indexOf(d.k) < 0) return; if (area && d.area !== area) return; var s = score(q, d); if (s > sc || (s === sc && s && d.src === HERE && top.src !== HERE)) { sc = s; top = d; } });
    return sc >= (min || 2) ? { d: top, s: sc } : null;
  }
  function first(k, area) { var x = docs.filter(function (d) { return d.k === k && (!area || d.area === area); }); return x[0] || null; }
  function list(arr, n) { return '• ' + arr.slice(0, n || arr.length).join('\n• '); }
  function contacts(S1, lastQ) {
    var find = function (sel) { var el = document.querySelector(sel); PAGES.forEach(function (n) { if (!el && SRC[n]) el = SRC[n].querySelector(sel); }); return el; };
    var wa = find('a[href*="wa.me/"]'), tg = find('a[href^="https://t.me/"]'), mail = find('a[href^="mailto:"]'), out = [];
    if (wa) { var num = (wa.getAttribute('href').match(/wa\.me\/(\d+)/) || [])[1]; if (num) out.push({ t: 'out', label: S1.b.wa, href: 'https://wa.me/' + num + '?text=' + encodeURIComponent(S1.wa + (lastQ ? '\n' + S1.lastQ + ' ' + lastQ : '')) }); }
    if (tg) out.push({ t: 'out', label: S1.b.tg, href: tg.getAttribute('href').split('?')[0] });
    if (mail) out.push({ t: 'out', label: S1.b.mail, href: mail.getAttribute('href').split('?')[0] + '?subject=' + encodeURIComponent('pawelsweb.pl') + (lastQ ? '&body=' + encodeURIComponent(S1.lastQ + ' ' + lastQ) : '') });
    return out;
  }
  function act(d, label) {
    if (!d || !d.act) return [];
    var a = {}; for (var k in d.act) a[k] = d.act[k];
    a.label = label; return [a];
  }
  function detailLabel(L) { return LBL.details || L.b.details; }
  // what to say after a price: websites have fixed prices or an individual quote, AI modules a starting price
  function tail(L, area, txt0) {
    if (area !== 'web') return L.priceTail;
    var first = String(txt0).split('\n')[0];
    if (/indywidualn|individual|індивідуальн|индивидуальн/i.test(first)) return L.indivTail;
    return /(^|\s)(od|from|від|от)\s/i.test(first) && !/\n/.test(txt0) ? L.priceTail : L.fixedTail;
  }

  function clean(r) { r.acts = (r.acts || []).filter(function (a) { return a && a.label; }); return r; }
  function answer(text, lang) {   // an object, or a Promise of one when an integration page has to be read first
    var r = answer0(text, lang);
    return r && r.then ? r.then(clean) : clean(r);
  }
  // "do you integrate with X": the integration's own page (/integrations/<slug>/), read once when asked
  var IP = {};
  function intPage(href) {
    if (IP[href]) return IP[href];
    var path = href; try { path = new URL(href, location.href).pathname; } catch (e) {}
    if (path === location.pathname) return (IP[href] = Promise.resolve(document));
    return (IP[href] = fetch(href, { credentials: 'same-origin' }).then(function (r) { return r.ok ? r.text() : ''; })
      .then(function (h) { return h ? new DOMParser().parseFromString(h, 'text/html') : null; }).catch(function () { return null; }));
  }
  function intAnswer(d, q, L) {
    var go = { t: 'link', href: d.page, label: L.b.integOne };
    return intPage(d.page).then(function (P) {
      if (!P || !P.querySelector('.ax-lead, #o-aplikacji')) return { text: L.integYes.replace('{x}', d.name), acts: [go] };
      var local = P === document;
      if (local) go = { t: 'el', sel: '#o-aplikacji', sec: '#o-aplikacji', label: L.b.show };
      // a specific question about the tool ("does Shopify charge for the API?") gets the page's FAQ entry
      var qq = q.split(d.brand).join(' '), fq = null, fs = 0;
      qa('#pytania details', P).forEach(function (el, i) {
        var t = txt(el.querySelector('summary')), a = txt(el.querySelector('.q-a')), dd = { tt: set(toks(t)), xt: set(toks(t + ' ' + a)) }, sc = score(qq, dd);
        if (sc > fs) { fs = sc; fq = { el: el, i: i, a: a }; }
      });
      if (fq && fs >= 4) return { text: cut(fq.a, 700), acts: [local ? { t: 'faq', sel: ref(fq.el), sec: '#pytania', label: L.b.show } : { t: 'link', href: d.page + '#pytania', then: { t: 'faq', sel: '#pytania details', i: fq.i, sec: '#pytania' }, label: L.b.integOne }] };
      var lead = txt(P.querySelector('.ax-lead')) || txt(P.querySelector('#o-aplikacji .lead'));
      var ben = qa('#o-aplikacji .dt-list li', P).map(function (x) { return txt(x); }).slice(0, 3), time = txt(P.querySelector('.ax-time'));
      return { text: cut(d.name + ' — ' + lead + (ben.length ? '\n• ' + ben.join('\n• ') : '') + (time ? '\n' + time : ''), 700), acts: [go] };
    });
  }
  function toolAnswer(t, q, L) { return t.d.page ? intAnswer(t.d, q, L) : { text: cut(t.d.body, 700), acts: act(t.d, L.b.integOne) }; }
  function answer0(text, lang) {
    var L = S[lang] || S.en;
    if (!docs) build();
    var q = norm(text);
    if (!q) return { text: L.fallback, acts: contacts(L) };
    var aiQ = R.ai.test(q);
    ctx.webQ = R.web.test(q) && !aiQ;                 // the question is about websites / SEO
    ctx.web = ctx.webQ || (HERE === 'web' && !aiQ);   // ... or it is asked on the websites page and is not about AI
    var wa = ctx.web ? 'web' : 'ai';
    if (R.hi.test(q)) return { text: L.hi };
    if (R.thanks.test(q)) return { text: L.thanks, acts: contacts(L) };
    if (R.who.test(q)) return { text: L.who, acts: contacts(L) };
    var isPrice = R.price.test(q), isLead = R.lead.test(q);
    if (R.proc.test(q) && !isPrice) {
      var pr0 = first('proc', wa) || first('proc');
      if (pr0) return { text: L.process + '\n' + list(pr0.steps), acts: act(pr0, L.b.show) };
    }
    // questions about timing or about help after the launch: the FAQ entry on that topic first
    var topics = [R.time].concat(isPrice ? [] : [R.after]);
    for (var ti = 0; ti < topics.length; ti++) {
      var re = topics[ti]; if (!re.test(q)) continue;
      var tf = null, ts = 0;
      docs.forEach(function (d) { if (d.k !== 'faq') return; var s1 = score(q, d) + (re.test(norm(d.title)) ? 4 : 0); if (s1 > ts) { ts = s1; tf = d; } });
      if (tf && ts >= 4) return { text: cut(tf.body, 700), acts: act(tf, L.b.show) };
    }

    // a named tool ("Shopify", "Telegram"...) wins over everything except a direct request to talk
    var tool = best(q, ['int'], 6);
    if (tool && tool.d.brand === 'make' && lang === 'en' && !/(make com|integromat|(in|with|on|via|and) make($|\s)|make (scenario|integration|automation))/.test(q)) tool = null;   // "make" is also an English verb
    if (tool && !isLead && !isPrice) return toolAnswer(tool, q, L);

    // prices live on the pricing page (#ai and #strony); older pages kept them in #cennik on home and web
    var pSrc = SRC.pricing || HERE === 'pricing' || !(SRC.home || SRC.web) ? 'pricing' : null;
    var webPriceAct = pSrc ? secAct('pricing', '#strony', L.b.webPrice) : secAct('web', '#cennik', L.b.webPrice);
    var aiPriceAct = pSrc ? secAct('pricing', '#ai', L.b.aiPrice) : secAct('home', '#cennik', HERE === 'web' ? L.b.aiPrice : L.b.price);
    if (isPrice) {
      var area = over.price[wa].length ? wa : (wa === 'web' ? 'ai' : 'web');
      var pAct = area === 'web' ? webPriceAct : aiPriceAct;
      var q2 = q.replace(new RegExp(R.price.source, 'g'), ' '), q2g = q2.replace(GENERIC, ' ');
      var cat = best(q2, ['pcat'], 3, area), row = best(q2, ['price'], 3, area), svc = area === 'web' ? best(q2g, ['ws'], 3) : null, faq = best(q2, ['faq'], 4);
      // a named service ("sklep", "SEO", "logo") answers with its card and detail window; "a website" alone gets the price group
      var catg = svc && best(q2g, ['pcat'], 3, area), rowg = svc && best(q2g, ['price'], 3, area);
      // "how much is a website?" with no service named: the whole website price group, not its first row
      if (area === 'web' && !toks(q2g).length) { var g0 = docs.filter(function (d) { return d.k === 'pcat' && d.area === 'web' && /\d/.test(d.body.split('\n')[1] || ''); })[0]; if (g0) { cat = { d: g0, s: 99 }; svc = null; } }
      if (svc && svc.s >= Math.max(catg ? catg.s : 0, rowg ? rowg.s : 0)) return { text: cut(svc.d.body, 700) + '\n' + tail(L, area, svc.d.body), acts: act(svc.d, detailLabel(L)).concat([pAct]) };
      if (cat && (!row || cat.s >= row.s)) {
        // websites: the fixed-price list, plus what is priced individually
        var extra = area === 'web' ? docs.filter(function (d) { return d.k === 'pcat' && d.area === 'web' && d !== cat.d && d.names && d.names.length; }).map(function (d) { return d.head + ': ' + d.names.join(', ') + '.'; }).join('\n') : '';
        return { text: cat.d.body + (extra ? '\n' + extra : '') + '\n' + tail(L, area, cat.d.body), acts: act(cat.d, area === 'web' ? L.b.webPrice : pAct.label) };
      }
      if (row && (!faq || row.s >= faq.s)) return { text: row.d.body + ' ' + tail(L, area, row.d.body), acts: act(row.d, area === 'web' ? L.b.webPrice : pAct.label) };
      if (faq) return { text: cut(faq.d.body, 700), acts: [pAct] };
      if (area === 'web') return { text: L.webPrice + '\n' + list(over.price.web) + '\n' + L.fixedTail, acts: [webPriceAct] };
      if (over.price.ai.length) return { text: L.price + '\n' + list(over.price.ai) + '\n' + L.webAlt + ' ' + L.priceTail, acts: [aiPriceAct, webPriceAct] };
      if (tool && !isLead) return toolAnswer(tool, q, L);
    }
    if (isLead) return { text: L.lead, acts: contacts(L, text) };

    // the portfolio of websites ("what websites have you made?")
    var worksQ = R.cases.test(q) && (ctx.webQ || /portfoli|realizac|роботи|портфол/.test(q) || (HERE === 'web' && !/wdrozen|case|кейс|впровадж|system|систем|automat|автомат/.test(q)));
    if (worksQ && over.works.length) {
      var w1 = best(q.replace(GENERIC, ' '), ['work'], 5);
      if (w1) return { text: cut(w1.d.body, 700), acts: act(w1.d, L.b.site) };
      return { text: L.works + (over.worksN ? ' (' + over.worksN + ')' : '') + ':\n' + list(over.works, 8), acts: [secAct('web', '#realizacje', L.b.works)] };
    }
    var strongFaq = best(q, ['faq'], 6);
    if (strongFaq) return { text: cut(strongFaq.d.body, 700), acts: act(strongFaq.d, L.b.show) };

    // websites and SEO: a named service, an FAQ entry, or the list of services
    if (ctx.webQ && over.ws.length) {
      var s1 = best(q.replace(GENERIC, ' '), ['ws'], 3);
      if (s1) return { text: cut(s1.d.body, 700), acts: act(s1.d, detailLabel(L)).concat([webPriceAct]) };
      var wf = /(can|could|will) you|do you (make|build|do|create)|zrobic|robic|mozec|зроб|робит|может/.test(q) ? null : best(q, ['faq'], 4, 'web');   // "can you make me a website?" -> what we do
      if (wf) return { text: cut(wf.d.body, 700), acts: act(wf.d, L.b.show) };
      return { text: L.ws + '\n' + list(over.ws), acts: [secAct('web', '#uslugi', L.b.ws), webPriceAct] };
    }

    var indHit = best(q, ['ind'], 3);
    if (indHit && (R.ind.test(q) || indHit.s >= 3)) { var other = best(q, ['card', 'sol', 'case', 'faq', 'ws'], indHit.s + 1); if (!other) return { text: cut(indHit.d.body, 700), acts: act(indHit.d, L.b.ind) }; }
    if (R.team.test(q) && over.team.length && !best(q, ['card', 'sol'], 5)) {
      var tm = best(q, ['team'], 5);
      if (tm) return { text: cut(tm.d.body, 700), acts: act(tm.d, detailLabel(L)) };
      return { text: (over.teamLead || over.teamHead) + '\n' + list(over.team), acts: [secAct('home', '#zespol', L.b.team)] };
    }
    // overviews
    if (R.cases.test(q) && over.cases.length && !best(q, ['case'], 5)) return { text: L.cases + '\n' + list(over.cases), acts: [secAct('home', '#wdrozenia', L.b.cases)] };
    if (R.ind.test(q) && over.ind.length && !best(q, ['ind'], 4)) return { text: L.ind + '\n' + list(over.ind), acts: [secAct('home', '#branze', L.b.ind)] };
    if (R.integ.test(q) && over.integ.length) return { text: L.integ + '\n' + over.integ.slice(0, 16).join(', ') + (over.integ.length > 16 ? '…' : '') + '\n' + L.integTail, acts: [secAct('home', '#integracje', L.b.integ)] };
    if (R.sol.test(q) && !ctx.web && over.sol.length && !best(q, ['card', 'sol'], 5)) return { text: L.sol + '\n' + list(over.sol), acts: [secAct('home', '#rozwiazania', L.b.sol)] };
    if (R.sol.test(q) && ctx.web && over.ws.length && !best(q, ['ws'], 5)) return { text: L.ws + '\n' + list(over.ws), acts: [secAct('web', '#uslugi', L.b.ws), webPriceAct] };

    var hit = best(q, ['faq', 'sol', 'card', 'case', 'ind', 'int', 'about', 'proc', 'team', 'ws', 'sites'], 3);
    if (hit) {
      var d = hit.d, label = { faq: L.b.show, sol: L.b.sol, card: detailLabel(L), 'case': detailLabel(L), ind: L.b.ind, int: L.b.integOne, about: L.b.show, proc: L.b.show, team: detailLabel(L), ws: detailLabel(L), sites: L.b.portfolio }[d.k];
      if (d.k === 'proc') return { text: L.process + '\n' + list(d.steps), acts: act(d, label) };
      return { text: cut(d.body || d.text, 700), acts: act(d, label).concat(d.k === 'ws' ? [webPriceAct] : []) };
    }
    if (R.web.test(q)) { var s = first('sites'); if (s) return { text: s.body, acts: act(s, L.b.portfolio) }; }
    return { text: L.fallback, acts: contacts(L, text) };
  }

  window.pwOffline = { answer: answer, prepare: prepare, rebuild: function () { docs = null; } };
  Object.defineProperty(window.pwOffline, 'ready', { get: prepare });   // older chat.js waits on .ready
})();
