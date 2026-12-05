# New sections for pawelsweb.pl — shared rules

Site: studio for AI systems, automations and websites (Poland, EU, USA). Voice: a strong, calm, premium company — always "we" (my / nasz zespół), the reader is "Ty" (Twoja firma). Never say or imply the studio is one person. No hype, no exclamation marks.

## How a section is built
- Each section lives in its own files: `redesign/sections/<name>.html` (one `<section>`), `<name>.css`, `<name>.js`. Edit ONLY your own three files.
- The template `redesign/v2_template.html` has a marker `<!--SEC:<name>-->`; the build pastes your HTML there, appends your CSS at the end of the main `<style>`, and pastes your JS inside the main script IIFE (where `root` = `document.documentElement` and `RM` = prefers-reduced-motion boolean already exist).
- Build: `cd /Users/pauls/claude-projects/personal-page && I18N_DRAFT=1 python3 redesign/build_v2.py`
- Preview server is already running: http://localhost:4599/pl/ (Polish = source). Also check `?theme=dark` and `?fx=full`.
- Screenshots: `SIZES="390x844@2,375x553@2" STOPS="..." node ~/.claude/skills/web-delivery-checklist/screens.mjs http://localhost:4599 <outDir> '/pl/?fx=full#<id>'` — run max 3 sizes per call (headless Chrome runs out of memory). Then LOOK at the sheets. Desktop: `SIZES="1440x900@1,1024x768@1"`.
- Do not touch other files. Do not commit, push or deploy anything.

## Text and translation (important)
- Write all copy in POLISH (it is the source; English and Ukrainian are made from it automatically later).
- Every visible word must be in the HTML as text — never in JS strings, CSS `content:` or `data-*` attributes (those cannot be translated). If an animation shows text step by step, put all of it in the DOM and reveal it with classes.
- Keep sentences in one element; inline tags `<b> <em> <small> <br>` inside a sentence are fine.
- No client names, no client logos, no screenshots of client systems. Tool names (Telegram, WhatsApp, Gmail, Notion, Google Sheets, Stripe, Przelewy24, WooCommerce, Shopify, HubSpot, Pipedrive, Make, n8n, OpenAI, Claude, ElevenLabs, Cloudflare, WordPress, Supabase) are fine as plain text.
- Never invent numbers, clients, reviews or results. Use only facts given in your brief.

## Look (match the existing site)
- Read the existing CSS in `redesign/v2_template.html` first: tokens on `:root`, `.eyebrow`, `.h2` (with `<em>` = gradient words), `.lead`, `.sec-head`, `.wrap`, glass cards (search `.tile`, `.agent{`, `.ag-box`, `.lead-card`, `.p-panel`), radii `--r` 22px / `--r-l` 30px / `--r-xl` 36px.
- Colours ONLY through tokens: `--ink --text --muted --bg --bg-2 --paper --line --glass --glass-2 --glass-bd --glass-hl`, accents `--a1` (light lime: highlights, live dots, ticks; dark text on it), `--a2` (saturated orange: actions/progress; white text on it), `--a3` (violet: atmosphere/glow). Use `color-mix(in srgb, var(--a2) 20%, transparent)` for tints. White/black only as low-alpha shadow/highlight. The palette switcher changes --a1..--a3 live, and there is a light theme (default) and a dark theme (`[data-theme="dark"]`): check both.
- Font is inherited (General Sans). `JetBrains Mono` is loaded for small technical labels.
- Minimal, airy, premium: large whitespace, thin borders, soft shadows, rounded glass cards. Not busy.

## Motion (required, and cheap)
- Section entry: `data-reveal` (optionally `style="--i:n"` for cascade) — the site's observer adds `.is-in`.
- Each visual is a small animated scene (chat that types, flow with a travelling pulse, document filling, kanban card moving, KPIs counting, chart drawing, video timeline…) built only with HTML/CSS/inline SVG.
- Animate only `transform` and `opacity` (SVG `stroke-dashoffset` is ok). No `filter`/`backdrop-filter` on moving elements, no layout properties in animations, no canvas/WebGL, no external libraries, no images.
- Pause when offscreen: your JS creates its own IntersectionObserver on your animated containers and toggles class `is-off` (the site already has `.is-off,.is-off *{animation-play-state:paused!important}`); JS timers must stop when offscreen or when `document.hidden`.
- `RM` true → show the final, static state of each scene, no timers.

## Phone first
- Must be perfect at 320, 375, 390, 412 wide, then 768, 1024, 1440, 1920. No horizontal page scroll (check `document.documentElement.scrollWidth === innerWidth`), text ≥ 14px on phones, tap targets ≥ 40px.
- Section ids and class prefixes must be unique (use your own prefix).
- Accessibility: tabs = `role="tablist"/"tab"/"tabpanel"`, `aria-selected`, arrow keys; decorative scenes `aria-hidden="true"` (their text still in DOM).

## Detail windows (shared component — use it, don't build your own)
Everything we present (each service, case, specialisation, step…) must open a detail window with extended info, an illustration and an animated example.
- Content: one `<template id="dt-<yourprefix>-<slug>">…</template>` per item, inside your section HTML. First child: `<span class="dt-crumb-src" hidden>Section · Item</span>` (breadcrumb text, translatable). Then your content. Ready classes (see `sections/detail.css`): `.dt-h` (title, `<em>` = gradient), `.dt-lead`, `.dt-stage` (illustration area with soft background), `.dt-grid` + `.dt-card` (two columns → one on phones), `.dt-k` (small mono label), `.dt-list` (benefit list with lime dots), `.dt-steps` (numbered steps), `.dt-tags`, `.dt-foot` + `.dt-price` (e.g. `<span class="dt-price">od <b>1 990 zł</b> netto</span>`) and CTA buttons (`.btn btn-blue` → https://wa.me/48500864204 target=_blank rel=noopener; secondary `.btn btn-line` → `#cennik`).
- Trigger: add `data-detail="dt-…"` to the card (make it keyboard-reachable: a `<button>` inside, or the card itself with `tabindex="0" role="button"`), and a visible `<button class="dt-more" type="button" data-detail="dt-…">Szczegóły</button>`. The shared script (`sections/detail.js`) opens/closes, traps focus, Esc/scrim/× close, locks scroll; on phones it is a bottom sheet.
- Animations inside a window: CSS keyframe loops that start when the content is inserted (they are cloned fresh on every open), or listen to `document.addEventListener('dt:open', e => e.detail.body …)` / `dt:close` to start/stop JS. Cheap: transform/opacity only. Reduced motion → static final state.
- All window text in the template HTML (translatable), never in JS.

## "Like real" dashboards and UIs (client requirement)
Mock interfaces must look like real, minimal SaaS products, not cartoons: app chrome (top bar with breadcrumb/search, slim sidebar with icons), real-looking data (tables with column headers, aligned numbers, dates, status pills, initials avatars), charts with axes/gridlines/labels and a tooltip, consistent 12–14px UI type, neutral greys + one accent (`--a2`), hairline borders, generous whitespace. Motion = what a real user would see: a cursor moving and clicking, a row appearing, a number updating, a toast sliding in.
