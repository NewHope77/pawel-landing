/* pawelsweb.pl website assistant — one script tag:
 *   AI mode:      <script src="https://<worker>.workers.dev/chat.js" data-privacy="/polityka-prywatnosci/" defer></script>
 *   offline mode: <script src="/assistant/chat.js" data-offline defer></script>   (no server, no key: answers from the page itself, offline.js)
 * chat.css (and offline.js in offline mode) load automatically from the same folder unless data-css="off".
 * Language follows <html lang> (en / pl / uk). Nothing is sent anywhere except the endpoint above. */
(function () {
  'use strict';
  if (window.__pwAssistant) return;
  window.__pwAssistant = true;

  var me = document.currentScript || document.querySelector('script[src*="chat.js"]');
  // endpoint: data-endpoint, or the origin the script was loaded from (the Worker serves /chat.js itself)
  var OFFLINE = !!(me && me.hasAttribute('data-offline'));
  var API = ((me && (me.getAttribute('data-endpoint') || (me.src && new URL(me.src).origin))) || '').replace(/\/$/, '');
  if (!API && !OFFLINE) { console.warn('[assistant] data-endpoint missing'); return; }
  var RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (OFFLINE && !window.pwOffline) { var os = document.createElement('script'); os.src = me.src.replace(/chat\.js(\?.*)?$/, 'offline.js' + (me.src.split('?')[1] ? '?' + me.src.split('?')[1] : '')); document.head.appendChild(os); }
  var PRIVACY = me && me.getAttribute('data-privacy');
  if (me && me.getAttribute('data-css') !== 'off') {
    var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = me.src.replace(/chat\.js(\?.*)?$/, 'chat.css' + (me.src.split('?')[1] ? '?' + me.src.split('?')[1] : ''));
    document.head.appendChild(l);
  }

  var lang = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase();
  if (lang === 'ua') lang = 'uk';
  if (['en', 'pl', 'uk'].indexOf(lang) < 0) lang = 'en';

  var T = {
    en: { launch: 'Ask AI', title: 'Studio assistant', sub: 'AI · answers right away', hello: 'Hi. I can tell you about our solutions, prices, timelines and case studies — or pass your enquiry to the team. What are you working on?', ph: 'Type your question…', send: 'Send', close: 'Close chat', note: 'AI assistant — it can make mistakes. Do not share sensitive data.', privacy: 'Privacy', chips: ['How much does automation cost?', 'How fast can you build a website?', 'I want to discuss a project'], err: 'Connection problem. Try again or message us on WhatsApp: +48 500 864 204.', op: 'Consultant', human: 'A consultant has joined the chat.', limit: 'Too many messages — please wait a minute.' },
    pl: { launch: 'Zapytaj AI', title: 'Asystent studia', sub: 'AI · odpowiada od razu', hello: 'Dzień dobry. Opowiem o naszych rozwiązaniach, cenach, terminach i wdrożeniach — albo przekażę zapytanie zespołowi. Nad czym pracujesz?', ph: 'Napisz pytanie…', send: 'Wyślij', close: 'Zamknij czat', note: 'Asystent AI — może się mylić. Nie podawaj danych wrażliwych.', privacy: 'Prywatność', chips: ['Ile kosztuje automatyzacja?', 'Jak szybko zrobicie stronę?', 'Chcę omówić projekt'], err: 'Problem z połączeniem. Spróbuj ponownie albo napisz na WhatsApp: +48 500 864 204.', op: 'Konsultant', human: 'Do czatu dołączył konsultant.', limit: 'Zbyt wiele wiadomości — poczekaj minutę.' },
    uk: { launch: 'Запитати AI', title: 'Асистент студії', sub: 'AI · відповідає одразу', hello: 'Вітаємо. Розповім про наші рішення, ціни, терміни й кейси — або передам ваш запит команді. Над чим ви працюєте?', ph: 'Напишіть запитання…', send: 'Надіслати', close: 'Закрити чат', note: 'AI-асистент — може помилятися. Не надсилайте чутливих даних.', privacy: 'Конфіденційність', chips: ['Скільки коштує автоматизація?', 'Як швидко зробите сайт?', 'Хочу обговорити проєкт'], err: 'Проблема зі з’єднанням. Спробуйте ще раз або напишіть у WhatsApp: +48 500 864 204.', op: 'Консультант', human: 'До чату приєднався консультант.', limit: 'Забагато повідомлень — зачекайте хвилину.' }
  }[lang];
  // offline mode: honest labels (answers come from the page, not from an AI model)
  if (OFFLINE) {
    var TO = {
      en: { launch: 'Questions?', sub: 'Answers right away · 24/7', note: 'The assistant answers from the information on this website. Do not share sensitive data.', hello: 'Hi. I can help you find information about our solutions, prices, timelines and case studies. What would you like to know?', chips: ['How much does an AI assistant cost?', 'How fast can you build a website?', 'What have you built so far?'] },
      pl: { launch: 'Masz pytanie?', sub: 'Odpowiada od razu · 24/7', note: 'Asystent odpowiada na podstawie informacji ze strony. Nie podawaj danych wrażliwych.', hello: 'Dzień dobry. Pomogę znaleźć informacje o naszych rozwiązaniach, cenach, terminach i wdrożeniach. O co chcesz zapytać?', chips: ['Ile kosztuje asystent AI?', 'Jak szybko zrobicie stronę?', 'Jakie wdrożenia już macie?'] },
      uk: { launch: 'Є питання?', sub: 'Відповідає одразу · 24/7', note: 'Асистент відповідає на основі інформації з сайту. Не надсилайте чутливих даних.', hello: 'Вітаємо. Допоможу знайти інформацію про наші рішення, ціни, терміни й кейси. Що вас цікавить?', chips: ['Скільки коштує AI-асистент?', 'Як швидко зробите сайт?', 'Які кейси у вас є?'] }
    }[lang];
    for (var k in TO) T[k] = TO[k];
  }

  // ---- state (per tab, survives page changes on the site) ----
  var KEY = OFFLINE ? 'pw-assistant-off-v1' : 'pw-assistant-v1';
  var st = { cid: null, log: [], lastOp: 0, watch: false };
  try { var saved = JSON.parse(sessionStorage.getItem(KEY) || 'null'); if (saved && saved.log) st = saved; } catch (e) {}
  function save() { try { sessionStorage.setItem(KEY, JSON.stringify({ cid: st.cid, log: st.log.slice(-60), lastOp: st.lastOp, watch: st.watch })); } catch (e) {} }

  // ---- DOM ----
  var ICON_CHAT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.5 11.6c0 4.3-3.8 7.7-8.5 7.7-1.1 0-2.1-.2-3.1-.5L4 20l1.3-3.7c-1.1-1.3-1.8-2.9-1.8-4.7C3.5 7.3 7.3 3.9 12 3.9s8.5 3.4 8.5 7.7z"/><path d="M8.6 11.7h.01M12 11.7h.01M15.4 11.7h.01" stroke-width="2.6"/></svg>';
  var ICON_X = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>';
  var ICON_SEND = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5.5 11.5 12 5l6.5 6.5"/></svg>';

  var root = document.createElement('div');
  root.className = 'pwa'; root.setAttribute('data-pwa', '');
  root.innerHTML =
    '<button class="pwa-launch" type="button" aria-haspopup="dialog" aria-expanded="false"><span class="pwa-orb">' + ICON_CHAT + '</span><span class="pwa-lbl"></span></button>' +
    '<div class="pwa-panel" role="dialog" aria-modal="false" hidden>' +
      '<div class="pwa-head"><span class="pwa-orb">' + ICON_CHAT + '</span><div class="pwa-title"><b></b><span></span></div><button class="pwa-x" type="button">' + ICON_X + '</button></div>' +
      '<div class="pwa-log" role="log" aria-live="polite" aria-relevant="additions"></div>' +
      '<div class="pwa-chips"></div>' +
      '<form class="pwa-form"><textarea class="pwa-in" rows="1" maxlength="1500"></textarea><button class="pwa-send" type="submit" disabled>' + ICON_SEND + '</button></form>' +
      '<div class="pwa-note"></div>' +
    '</div>';
  var $ = function (s) { return root.querySelector(s); };
  var launch = $('.pwa-launch'), panel = $('.pwa-panel'), log = $('.pwa-log'), chips = $('.pwa-chips'), form = $('.pwa-form'), input = $('.pwa-in'), sendBtn = $('.pwa-send');
  $('.pwa-lbl').textContent = T.launch;
  launch.setAttribute('aria-label', T.launch);
  $('.pwa-title b').textContent = T.title;
  $('.pwa-title span').textContent = T.sub;
  $('.pwa-x').setAttribute('aria-label', T.close);
  panel.setAttribute('aria-label', T.title);
  input.placeholder = T.ph; input.setAttribute('aria-label', T.ph);
  sendBtn.setAttribute('aria-label', T.send);
  var note = $('.pwa-note');
  note.textContent = T.note + (PRIVACY ? ' ' : '');
  if (PRIVACY) { var a = document.createElement('a'); a.href = PRIVACY; a.textContent = T.privacy; note.appendChild(a); }

  function mount() {
    document.body.appendChild(root);
    document.body.classList.add('pwa-on');
    render();
    arrive();
  }

  // ---- rendering ----
  function linkify(el, text) {
    var re = /(https?:\/\/[^\s)]+|[\w.+-]+@[\w-]+\.[\w.-]+|\+48[\s\d]{9,13}\d)/g, last = 0, m;
    while ((m = re.exec(text))) {
      el.appendChild(document.createTextNode(text.slice(last, m.index)));
      var a = document.createElement('a'), v = m[0];
      a.textContent = v;
      a.href = v.indexOf('@') > 0 && v.indexOf('http') !== 0 ? 'mailto:' + v : v.charAt(0) === '+' ? 'https://wa.me/' + v.replace(/\D/g, '') : v;
      if (a.href.indexOf('http') === 0) { a.target = '_blank'; a.rel = 'noopener'; }
      el.appendChild(a); last = m.index + v.length;
    }
    el.appendChild(document.createTextNode(text.slice(last)));
  }
  function bubble(item, typed, done) {
    var d = document.createElement('div');
    d.className = 'pwa-msg ' + ({ user: 'pwa-me', bot: 'pwa-bot', op: 'pwa-op', sys: 'pwa-sys' })[item.who];
    if (item.who === 'op') { var s = document.createElement('small'); s.textContent = T.op; d.appendChild(s); }
    var finish = function () { addActs(d, item.acts); if (done) done(); };
    if (typed && !RM) typeInto(d, item.text, finish); else { linkify(d, item.text); finish(); }
    return d;
  }
  // the reply appears letter by letter, like a live answer
  function typeInto(el, text, done) {
    var tn = document.createTextNode(''), i = 0, step = Math.max(2, Math.round(text.length / 110));
    el.appendChild(tn);
    (function tick() {
      i = Math.min(text.length, i + step); tn.data = text.slice(0, i); scroll();
      if (i < text.length) setTimeout(tick, 18); else { el.removeChild(tn); linkify(el, text); done(); }
    })();
  }
  // answer buttons: act on this page (tab, FAQ, detail window, scroll) or go to another page of the site and act there
  function pick(sel, i) { if (!sel) return null; return i != null ? document.querySelectorAll(sel)[i] || null : document.querySelector(sel); }
  function canRun(a) {
    if (a.t === 'out' || a.t === 'link') return !!a.href;
    if (a.t === 'detail') return !!(document.getElementById(a.id) || pick(a.sel, a.i));
    return !!(pick(a.sel, a.i) || (a.sec && document.querySelector(a.sec)));
  }
  function addActs(el, acts) {
    if (!acts || !acts.length) return;
    var box = document.createElement('div'); box.className = 'pwa-acts';
    acts.forEach(function (a) {
      if (!canRun(a)) return;
      var b = document.createElement(a.t === 'out' || a.t === 'link' ? 'a' : 'button');
      b.className = 'pwa-act' + (a.t === 'out' ? ' pwa-act-out' : '');
      b.textContent = a.label;
      if (b.tagName === 'A') {
        b.href = a.href;
        if (a.t === 'out') { b.target = '_blank'; b.rel = 'noopener'; }
        else b.addEventListener('click', function (e) { goLater(a, e); });
      }
      else { b.type = 'button'; b.addEventListener('click', function () { runAct(a); }); }
      box.appendChild(b);
    });
    if (box.children.length) { el.appendChild(box); scroll(); }
  }
  var NEXT = 'pw-assistant-next', reopen = false;
  function goLater(a, e) {   // a link to another page: remember what to do there (open a window, a tab...) and whether to keep the chat open
    try {
      var u = new URL(a.href, location.href);
      if (u.origin !== location.origin || u.pathname === location.pathname) return;
      sessionStorage.setItem(NEXT, JSON.stringify({ p: u.pathname, h: u.hash, then: a.then || null, open: root.classList.contains('pwa-open') && window.innerWidth > 520, at: Date.now() }));
      // we scroll there ourselves: without the #anchor the browser does not glide to it at the same time (the two scrolls overshoot)
      if (a.then && e && e.button === 0 && !e.metaKey && !e.ctrlKey && !e.shiftKey && !e.altKey) { e.preventDefault(); location.href = u.pathname + u.search; }
    } catch (x) {}
  }
  function runAct(a, arrived) {
    var el = pick(a.sel, a.i), sec = a.sec && document.querySelector(a.sec);
    var det = a.t === 'detail' && window.pwDetail && document.getElementById(a.id);
    if (!el && !sec && !det) return;
    var small = window.innerWidth <= 520, isOpen = root.classList.contains('pwa-open');
    // the detail window lies under the chat: hide the chat while it is open, bring it back after (not on phones)
    var hide = isOpen && (small || det);
    if (hide) { close(); reopen = !!det && !small; }
    var to = function (target, center) {   // scroll so the target sits below the site's sticky header
      var go = function (beh) {
        var nav = document.querySelector('header, .nav'), off = nav ? Math.min(nav.getBoundingClientRect().height, 120) + 16 : 16;
        var r = target.getBoundingClientRect(), y = Math.max(0, r.top + window.scrollY - (center ? Math.max(off, (window.innerHeight - r.height) / 2) : off));
        if (!beh && Math.abs(y - window.scrollY) < 24) return;
        window.scrollTo({ top: y, behavior: beh || 'instant' });
      };
      // just arrived from another page: the browser is still gliding to the #anchor and the page is still settling,
      // so jump at once and correct twice (a smooth scroll on top of the browser's one overshoots)
      if (arrived) { go('instant'); setTimeout(go, 450); setTimeout(go, 1200); }
      else go(RM ? 'auto' : 'smooth');
    };
    var go = function () {
      if (a.t === 'detail') {
        var tab = pick(a.tab, a.ti); if (tab && tab.getAttribute('aria-selected') !== 'true') tab.click();
        var target = el || sec; if (target) to(target, !!el);
        if (!det) return;
        setTimeout(function () { window.pwDetail.open(a.id, (el && el.querySelector('.dt-more')) || el || undefined); }, target && !RM ? 480 : 0);
      }
      else if (a.t === 'tab' || a.t === 'click') { if (!el) return to(sec); to(sec || el); setTimeout(function () { if (a.t === 'click' || el.getAttribute('aria-selected') !== 'true') el.click(); }, a.t === 'click' ? 500 : 0); }
      else if (a.t === 'faq' && el) { el.open = true; to(el, true); }
      else to(el || sec);
    };
    hide && !arrived ? setTimeout(go, 330) : go();
  }
  document.addEventListener('dt:close', function () { if (reopen) { reopen = false; setTimeout(open, 250); } });
  function arrive() {   // finish what a button on the previous page asked for
    var n = null;
    try { n = JSON.parse(sessionStorage.getItem(NEXT) || 'null'); sessionStorage.removeItem(NEXT); } catch (e) {}
    if (!n || Date.now() - n.at > 30000 || n.p.replace(/index\.html$/, '') !== location.pathname.replace(/index\.html$/, '')) return;
    var done = false, run = function () {
      if (done) return; done = true;
      if (n.then) {
        if (n.open && n.then.t === 'detail' && window.pwDetail && document.getElementById(n.then.id)) reopen = true;
        runAct(n.then, true);
      }
      if (n.open && !reopen) open();
      // the #anchor goes back into the address only now: set while the page is loading, the browser would glide to it too
      if (n.h && !location.hash) setTimeout(function () { try { history.replaceState(history.state, '', location.pathname + location.search + n.h); } catch (e) {} }, 300);
    };
    var later = function () { setTimeout(run, RM ? 50 : 350); };
    if (document.readyState === 'complete') later(); else { window.addEventListener('load', later, { once: true }); setTimeout(run, 3000); }
  }
  function render() {
    log.textContent = '';
    log.appendChild(bubble({ who: 'bot', text: T.hello }));
    st.log.forEach(function (it) { log.appendChild(bubble(it)); });
    chips.textContent = '';
    if (!st.log.some(function (i) { return i.who === 'user'; })) {
      T.chips.forEach(function (c) {
        var b = document.createElement('button'); b.type = 'button'; b.className = 'pwa-chip'; b.textContent = c;
        b.addEventListener('click', function () { send(c); });
        chips.appendChild(b);
      });
    }
    scroll();
  }
  function push(item, typed, done) { st.log.push(item); save(); log.appendChild(bubble(item, typed, done)); chips.textContent = ''; scroll(); }
  function scroll() { requestAnimationFrame(function () { log.scrollTop = log.scrollHeight; }); }
  var typing = null;
  function setTyping(on) {
    if (on && !typing) { typing = document.createElement('div'); typing.className = 'pwa-typing'; typing.innerHTML = '<i></i><i></i><i></i>'; log.appendChild(typing); scroll(); }
    if (!on && typing) { typing.remove(); typing = null; }
  }

  // ---- network ----
  var busy = false;
  function send(text) {
    text = (text || '').trim();
    if (!text || busy) return;
    busy = true; sendBtn.disabled = true;
    push({ who: 'user', text: text });
    setTyping(true);
    if (OFFLINE) return offlineReply(text);
    fetch(API + '/api/chat', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ cid: st.cid, lang: lang, message: text, page: location.pathname }) })
      .then(function (r) { return r.json().then(function (d) { return { status: r.status, d: d }; }); })
      .then(function (res) {
        setTyping(false);
        if (res.status === 429) { push({ who: 'sys', text: T.limit }); return; }
        if (res.status >= 400 || !res.d) throw new Error(String(res.status));
        st.cid = res.d.cid || st.cid; save();
        if (res.d.reply) push({ who: 'bot', text: res.d.reply });
        if (res.d.lead || res.d.handoff || res.d.mode === 'human') st.watch = true;
        save(); startPolling();
      })
      .catch(function () { setTyping(false); push({ who: 'sys', text: T.err }); })
      .then(function () { busy = false; sendBtn.disabled = !input.value.trim(); });
  }

  function offlineReply(text) {
    var tries = 0;
    (function wait() {   // offline.js loads in parallel; give it a moment on the very first question
      if (!window.pwOffline && tries++ < 40) return setTimeout(wait, 100);
      var ready = prepare();   // the other page of the site (prices, services) is read once; answer anyway after 3.5 s
      Promise.race([ready, new Promise(function (res) { setTimeout(res, 3500); })]).then(function () {
      var t0 = Date.now();
      // an answer may come later (an integration page is read first); the typing dots stay meanwhile
      Promise.resolve(window.pwOffline ? window.pwOffline.answer(text, lang) : { text: T.err }).catch(function () { return { text: T.err }; }).then(function (r) {
        setTimeout(function () {
          setTyping(false);
          push({ who: 'bot', text: r.text, acts: r.acts || [] }, true, function () { busy = false; sendBtn.disabled = !input.value.trim(); });
        }, Math.max(0, (RM ? 150 : 550 + Math.min(900, r.text.length * 3)) - (Date.now() - t0)));
      });
      });
    })();
  }

  // consultant replies (human handoff): every 4 s while the chat is open; every 20 s while closed, after a lead or a request for a person
  var pollTimer = null, pollEvery = 0, humanShown = st.log.some(function (i) { return i.who === 'op'; });
  function pollOnce() {
    if (!st.cid || document.hidden) return;
    fetch(API + '/api/poll?cid=' + encodeURIComponent(st.cid) + '&after=' + st.lastOp)
      .then(function (r) { return r.json(); })
      .then(function (d) {
        (d.messages || []).forEach(function (m) {
          if (!humanShown) { humanShown = true; push({ who: 'sys', text: T.human }); }
          push({ who: 'op', text: m.text });
          st.lastOp = Math.max(st.lastOp, m.at);
          if (!root.classList.contains('pwa-open')) launch.classList.add('pwa-unread');
        });
        if (d.mode === 'human') st.watch = true;
        save();
      }).catch(function () {});
  }
  function startPolling() {
    if (OFFLINE) return;
    var every = root.classList.contains('pwa-open') ? 4000 : st.watch ? 20000 : 0;
    if (!st.cid || every === pollEvery) return;
    clearInterval(pollTimer); pollTimer = null; pollEvery = every;
    if (every) { if (every === 4000) pollOnce(); pollTimer = setInterval(pollOnce, every); }
  }

  // ---- open / close ----
  var lastFocus = null;
  function prepare() {
    var o = window.pwOffline;
    return OFFLINE && o ? (o.prepare ? o.prepare() : o.ready || Promise.resolve()) : Promise.resolve();
  }
  function open() {
    prepare();
    lastFocus = document.activeElement;
    panel.hidden = false;
    requestAnimationFrame(function () { root.classList.add('pwa-open'); document.body.classList.add('pwa-open-body'); });
    launch.setAttribute('aria-expanded', 'true');
    setTimeout(function () { input.focus({ preventScroll: true }); }, 60);
    scroll();
    launch.classList.remove('pwa-unread');
    setTimeout(startPolling, 60);   // after the open class is set
  }
  function close() {
    root.classList.remove('pwa-open'); document.body.classList.remove('pwa-open-body');
    launch.setAttribute('aria-expanded', 'false');
    setTimeout(startPolling, 0);
    setTimeout(function () { if (!root.classList.contains('pwa-open')) panel.hidden = true; }, 320);
    if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true }); else launch.focus();
  }
  launch.addEventListener('click', open);
  launch.addEventListener('pointerenter', prepare);
  launch.addEventListener('focus', prepare);
  $('.pwa-x').addEventListener('click', close);
  root.addEventListener('keydown', function (e) { if (e.key === 'Escape' && root.classList.contains('pwa-open')) { e.stopPropagation(); close(); } });
  form.addEventListener('submit', function (e) { e.preventDefault(); var v = input.value; input.value = ''; autosize(); send(v); });
  input.addEventListener('keydown', function (e) { if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); form.requestSubmit ? form.requestSubmit() : form.dispatchEvent(new Event('submit')); } });
  function autosize() { input.style.height = 'auto'; input.style.height = Math.min(input.scrollHeight, 120) + 'px'; sendBtn.disabled = busy || !input.value.trim(); }
  input.addEventListener('input', autosize);
  // ?chat=open in the URL opens the panel (handy for links and tests)
  if (/[?&]chat=open/.test(location.search)) setTimeout(open, 50);
  window.pwAssistant = { open: open, close: close, send: send };

  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);
  startPolling();
})();
