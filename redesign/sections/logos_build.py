#!/usr/bin/env python3
"""Original brand logos -> redesign/sections/brands.json (used by brand.py for every app icon on the site).

Sources live in redesign/sections/logos/src/ (svgl.app, Simple Icons, Wikimedia Commons, the brands' own
sites). Every SVG is sanitised (no scripts, events, external links, <style>), ids are prefixed so symbols
can share one sprite, and raster app icons are reduced to 64 px PNG.
Run: python3 -I redesign/sections/logos_build.py
"""
import base64, io, json, pathlib, re, shutil, sys
import xml.etree.ElementTree as ET

SEC = pathlib.Path(__file__).resolve().parent
SRC = SEC / 'logos' / 'src'
SVG_NS, XLINK = 'http://www.w3.org/2000/svg', 'http://www.w3.org/1999/xlink'

# display name -> (source file in logos/src, mode, options)
#   svg  = original colours;  mono = Simple Icons glyph in the brand colour;  img = the brand's own app icon (raster)
B = {
 'Telegram': ('telegram.svg', 'svg'), 'WhatsApp': ('whatsapp.svg', 'svg'), 'Instagram': ('instagram.svg', 'svg'),
 'Messenger': ('messenger.svg', 'svg'), 'Gmail': ('gmail.svg', 'svg'), 'Outlook': ('outlook.svg', 'svg'),
 'Google Sheets': ('google-sheets.svg', 'svg'), 'Google Calendar': ('google-calendar.svg', 'svg'), 'Google Drive': ('google-drive.svg', 'svg'),
 'Notion': ('notion.svg', 'svg', {'recolor': {'#fff': 'none'}}), 'Slack': ('slack.svg', 'svg'), 'HubSpot': ('hubspot.si.svg', 'mono', {'c': '#FF7A59'}),
 'Pipedrive': ('pipedrive.png', 'img'), 'Stripe': ('stripe.si.svg', 'mono', {'c': '#635BFF'}),
 'Przelewy24': ('przelewy24.svg', 'svg'), 'PayU': ('payu.png', 'img', {'tile': True}), 'BLIK': ('blik.webp', 'img', {'tile': True}),
 'WooCommerce': ('woocommerce.png', 'img'), 'Shopify': ('shopify.svg', 'svg'), 'WordPress': ('wordpress.svg', 'svg'),
 'Make': ('make.png', 'img'), 'n8n': ('n8n.svg', 'svg'), 'Zapier': ('zapier-wm.svg', 'svg'),
 'OpenAI': ('openai.svg', 'svg', {'recolor': {'black': 'currentColor', '#000': 'currentColor', '#000000': 'currentColor'}}), 'Claude': ('claude.svg', 'svg'), 'ElevenLabs': ('elevenlabs.si.svg', 'mono', {'c': ''}),
 'Supabase': ('supabase.svg', 'svg'), 'Cloudflare': ('cloudflare.svg', 'svg'), 'Airtable': ('airtable.svg', 'svg', {'vb': '0 0 178 148'}),
    'Blender': ('blender.svg', 'svg'), 'Three.js': ('threejs.svg', 'svg', {'recolor': {'#000': 'currentColor'}}), 'WebGL': ('webgl.svg', 'svg'),
    'AutoCAD': ('autocad.svg', 'svg'), 'Remotion': ('remotion.svg', 'svg'),
    'Python': ('python.svg', 'svg'), 'Playwright': ('playwright.svg', 'svg'), 'glTF': ('gltf.si.svg', 'mono', {'c': '#87C540'}),
    # systems without a brand of their own: simple line icons in the site's style (gen-*.svg, drawn for the site, transparent)
    'AI': ('gen-ai.svg', 'svg'), 'AI (rozpoznawanie obrazu)': ('gen-vision.svg', 'svg'), 'API sklepu': ('gen-api.svg', 'svg'),
    'Serwer VPS': ('gen-server.svg', 'svg'), 'Web Push': ('gen-bell.svg', 'svg'), 'PDF': ('gen-pdf.svg', 'svg'), 'DOCX': ('gen-docx.svg', 'svg'),
    'Rozmowa online': ('gen-video.svg', 'svg'), 'Mapa procesu': ('gen-flow.svg', 'svg'), 'Testy na Twoich danych': ('gen-test.svg', 'svg'),
    'Monitoring': ('gen-pulse.svg', 'svg'), 'Telefony i komputery': ('gen-devices.svg', 'svg'), 'model-viewer': ('gen-cube.svg', 'svg'),
    'USDZ': ('gen-3dfile.svg', 'svg'), 'WebP': ('gen-image.svg', 'svg'), 'Schema.org': ('gen-schema.svg', 'svg'),
 'Calendly': ('calendly.svg', 'svg'),
 'Viber': ('viber.si.svg', 'mono', {'c': '#7360F2'}), 'SMSAPI': ('smsapi.png', 'img'), 'Twilio': ('twilio.svg', 'svg'),
 'Microsoft Teams': ('microsoft-teams.svg', 'svg'), 'Aircall': ('aircall.png', 'img'), 'LinkedIn': ('linkedin.svg', 'svg'),
 'Salesforce': ('salesforce.svg', 'svg'), 'Zoho CRM': ('zoho.svg', 'svg', {'vb': '0 0 1024 362'}), 'Bitrix24': ('bitrix24.png', 'img'),
 'monday.com': ('monday.png', 'img'), 'ActiveCampaign': ('activecampaign.webp', 'img'), 'Mailchimp': ('mailchimp.png', 'img'),
 'Klaviyo': ('klaviyo.png', 'img'), 'Intercom': ('intercom.si.svg', 'mono', {'c': ''}), 'Zendesk': ('zendesk.si.svg', 'mono', {'c': '#03363D'}),
 'ClickUp': ('clickup.svg', 'svg'), 'Trello': ('trello.svg', 'svg'), 'Google Gemini': ('gemini.svg', 'svg'),
 'Allegro': ('allegro-wm.svg', 'svg'), 'BaseLinker': ('baselinker.png', 'img'), 'Shoper': ('shoper.png', 'img', {'tile': False}), 'IdoSell': ('idosell.png', 'img'),
 'PrestaShop': ('prestashop.si.svg', 'mono', {'c': '#DF0067'}), 'Magento (Adobe Commerce)': ('magento.svg', 'svg', {'vb': '0 0 44 51'}),
 'Wix': ('wix.si.svg', 'mono', {'c': ''}), 'Webflow': ('webflow.svg', 'svg'), 'OLX': ('olx.png', 'img'), 'Amazon': ('amazon.svg', 'svg'),
 'PayPal': ('paypal.svg', 'svg'), 'Tpay': ('tpay.png', 'img'), 'Klarna': ('klarna.png', 'img'), 'Revolut Business': ('revolut.si.svg', 'mono', {'c': ''}),
 'Apple Pay': ('applepay.si.svg', 'mono', {'c': ''}), 'Google Pay': ('googlepay.si.svg', 'mono', {'c': ''}), 'SumUp': ('sumup.png', 'img', {'tile': True}),
 'InPost': ('inpost.png', 'img'), 'DPD': ('dpd.png', 'img'), 'DHL': ('dhl.svg', 'svg', {'recolor': {'#ffd600': 'none'}}), 'GLS': ('gls.svg', 'svg', {'dk': True}),
 'Poczta Polska': ('poczta-polska.png', 'img'), 'UPS': ('ups.si.svg', 'mono', {'c': '#150458'}), 'Nova Post': ('nova-post.png', 'img'),
 'Furgonetka': ('furgonetka.png', 'img'), 'Fakturownia': ('fakturownia.png', 'img'), 'iFirma': ('ifirma.png', 'img'),
 'wFirma': ('wfirma.svg', 'svg', {'recolor': {'white': '#1a0fa0', '#fff': '#1a0fa0', '#ffffff': '#1a0fa0'}}), 'inFakt': ('infakt.png', 'img'),
 'KSeF': ('ksef.ico', 'img'), 'Comarch ERP Optima': ('comarch.png', 'img'), 'Subiekt nexo': ('subiekt.png', 'img'), 'enova365': ('enova365.jpg', 'img'),
 'DocuSign': ('docusign.png', 'img'), 'Autenti': ('autenti.svg', 'svg', {'recolor': {'#29333d': 'currentColor'}}), 'Adobe Acrobat Sign': ('adobe-sign.svg', 'svg'),
 'Dropbox': ('dropbox.svg', 'svg'), 'OneDrive': ('onedrive.svg', 'svg'), 'SharePoint': ('sharepoint.svg', 'svg'),
 'Google Docs': ('googledocs.si.svg', 'mono', {'c': '#4285F4'}), 'Power BI': ('power-bi.svg', 'svg'), 'Looker Studio': ('looker.si.svg', 'mono', {'c': '#4285F4'}),
 'Microsoft Excel': ('microsoft-excel.svg', 'svg'), 'Google Analytics': ('google-analytics.svg', 'svg'), 'BigQuery': ('bigquery.si.svg', 'mono', {'c': '#669DF6'}),
 'Booksy': ('booksy.png', 'img'), 'ZnanyLekarz': ('znanylekarz.png', 'img'), 'Microsoft Bookings': ('microsoft-bookings.svg', 'svg'),
 'Cal.com': ('cal-com.svg', 'svg', {'recolor': {'#292929': 'currentColor'}}), 'Profil Firmy w Google': ('google-g.svg', 'svg'), 'Mistral AI': ('mistral.svg', 'svg'),
 'Power Automate': ('power-automate.svg', 'svg'),
 'Remotion': ('remotion.svg', 'svg'), 'Python': ('python.svg', 'svg'), 'Playwright': ('playwright.svg', 'svg'),
 'Google Search Console': ('searchconsole.si.svg', 'mono', {'c': '#458CF5'}), 'DeepL': ('deepl.png', 'img'),
 'PWA': ('pwa.si.svg', 'mono', {'c': '#5A0FC8'}), 'Higgsfield': ('higgsfield.png', 'img'), 'FLUX': ('flux.svg', 'svg', {'recolor': {'white': 'none', '#07130e': 'currentColor'}}),
}
ALIAS = {'Dysk Google': 'Google Drive', 'Gmail API': 'Gmail', 'Alerty w Telegramie': 'Telegram', 'Search Console': 'Google Search Console',
         'Gemini': 'Google Gemini', 'Magento': 'Magento (Adobe Commerce)', 'Zoho': 'Zoho CRM', 'Mistral': 'Mistral AI',
         'Comarch Optima': 'Comarch ERP Optima', 'Subiekt': 'Subiekt nexo', 'Google Business Profile': 'Profil Firmy w Google', 'Excel': 'Microsoft Excel',
         'Powiadomienia push': 'Web Push'}

DROP = {'script', 'style', 'metadata', 'title', 'desc', 'foreignObject', 'a', 'iframe', 'animate', 'set', 'animateTransform', 'animateMotion'}
esc = lambda v: v.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')


def local(tag):
    return tag.split('}', 1)[1] if tag.startswith('{') else tag


def css_rules(root):
    rules = {}
    for st in root.iter():
        if local(st.tag) != 'style' or not st.text: continue
        txt = re.sub(r'@media[^{]*\{(?:[^{}]*\{[^}]*\})*[^}]*\}', '', st.text)     # drop media queries (dark-mode variants)
        for sel, body in re.findall(r'([^{}]+)\{([^}]*)\}', txt):
            for s in sel.split(','):
                m = re.fullmatch(r'\s*\.([\w-]+)\s*', s)
                if m: rules[m.group(1)] = rules.get(m.group(1), '') + body.strip().rstrip(';') + ';'
    return rules


def ser(el, pfx, rules, recolor):
    tag = local(el.tag)
    if tag in DROP or el.tag.startswith('{http://www.inkscape') or el.tag.startswith('{http://sodipodi'): return ''
    attrs = []
    style = ''
    for k, v in el.attrib.items():
        name = local(k)
        if k.startswith('{') and XLINK not in k: continue                      # inkscape:, sodipodi:, xml:space …
        if name.lower().startswith('on') or name in ('class', 'style') or name.startswith('data-'): continue
        if name == 'href':
            if not (v.startswith('#') or (tag == 'image' and v.startswith('data:image/'))): continue
            if v.startswith('#'): v = '#' + pfx + '-' + v[1:]
        if name == 'id': v = pfx + '-' + v
        if 'url(' in v:
            if re.search(r'url\(\s*["\']?(?!#)', v): continue                 # external url()
            v = re.sub(r'url\(\s*["\']?#([^)"\']+)["\']?\s*\)', lambda m: f'url(#{pfx}-{m.group(1)})', v)
        if recolor and name in ('fill', 'stroke') and v.lower() in recolor: v = recolor[v.lower()]
        attrs.append(f'{name}="{esc(v)}"')
    for c in (el.get('class') or '').split():
        style += rules.get(c, '')
    style += el.get('style') or ''
    if style:
        style = re.sub(r'url\(\s*["\']?#([^)"\']+)["\']?\s*\)', lambda m: f'url(#{pfx}-{m.group(1)})', style)
        if re.search(r'url\(\s*["\']?(?!#)|expression|javascript:', style, re.I): style = ''
        if recolor:
            style = re.sub(r'(fill|stroke)\s*:\s*([^;]+)', lambda m: f'{m.group(1)}:{recolor.get(m.group(2).strip().lower(), m.group(2))}', style)
        if style: attrs.append(f'style="{esc(style)}"')
    if tag == 'svg':                                                            # nested <svg>: keep only geometry
        attrs = [a for a in attrs if a.split('=')[0] in ('x', 'y', 'width', 'height', 'viewBox', 'preserveAspectRatio', 'fill')]
    inner = (esc(el.text) if el.text and el.text.strip() and tag in ('text', 'tspan') else '') + ''.join(ser(c, pfx, rules, recolor) + (esc(c.tail) if c.tail and c.tail.strip() and tag in ('text', 'tspan') else '') for c in el)
    a = (' ' + ' '.join(attrs)) if attrs else ''
    return f'<{tag}{a}>{inner}</{tag}>' if inner else f'<{tag}{a}/>'


def svg_entry(path, pfx, vb=None, recolor=None):
    raw = path.read_text(encoding='utf-8', errors='replace')
    raw = re.sub(r'<!DOCTYPE[^>]*>', '', raw, flags=re.S)                       # no entities
    root = ET.fromstring(raw.encode('utf-8'))
    if not vb:
        vb = root.get('viewBox')
        if not vb:
            w, h = (re.sub(r'[^\d.]', '', root.get(k) or '24') for k in ('width', 'height'))
            vb = f'0 0 {w} {h}'
    rules = css_rules(root)
    inner = ''.join(ser(c, pfx, rules, {k.lower(): v for k, v in (recolor or {}).items()}) for c in root)
    if root.get('stroke'):
        at = ' '.join(f'{k}="{esc(root.get(k))}"' for k in ('fill', 'stroke', 'stroke-width', 'stroke-linecap', 'stroke-linejoin') if root.get(k))
        inner = f'<g {at}>{inner}</g>'
    elif root.get('fill') and root.get('fill') != 'none':
        rf = {k.lower(): v for k, v in (recolor or {}).items()}.get(root.get('fill').lower(), root.get('fill'))
        inner = f'<g fill="{esc(rf)}">{inner}</g>'
    return re.sub(r'[\d.]+', lambda m: m.group(0), vb.replace(',', ' ')), inner


def _lum(rgb):
    return (0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]) / 255


def clear_tile(im, force=None):
    """An app icon on a flat tile or disc -> the mark alone on a transparent background.
    The tile colour is the colour along the shape's own outline (works for rounded squares and circles);
    white parts of the mark then take the tile's colour, other colours stay."""
    from collections import Counter
    w, h = im.size; px = im.load()
    op = lambda x, y: 0 <= x < w and 0 <= y < h and px[x, y][3] > 200
    edge = [px[x, y] for y in range(h) for x in range(w) if op(x, y) and not all(op(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    allop = [px[x, y] for y in range(h) for x in range(w) if op(x, y)]
    if force is False or len(edge) < 20: return im, False
    if not force and len(allop) < .3 * w * h: return im, False
    q = Counter((r // 12, g // 12, b // 12) for r, g, b, a in edge)
    top, n = q.most_common(1)[0]
    if not force and n < .7 * len(edge): return im, False
    sel = [p for p in edge if (p[0] // 12, p[1] // 12, p[2] // 12) == top]
    bg = tuple(sum(p[i] for p in sel) / len(sel) for i in range(3))
    near = lambda p: ((p[0] - bg[0]) ** 2 + (p[1] - bg[1]) ** 2 + (p[2] - bg[2]) ** 2) ** .5 < 40
    if not force and sum(near(p) for p in allop) < .3 * len(allop): return im, False      # an outline, not a filled tile
    out = im.copy(); po = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = po[x, y]
            if a:
                d = ((r - bg[0]) ** 2 + (g - bg[1]) ** 2 + (b - bg[2]) ** 2) ** .5
                po[x, y] = (r, g, b, int(a * min(1, max(0, (d - 24) / 60))))
    rem = [po[x, y] for y in range(h) for x in range(w) if po[x, y][3] > 60]
    if len(rem) < .05 * len(allop): return im, False                         # the "tile" was the mark itself
    if rem and sum(min(p[:3]) > 190 for p in rem) / len(rem) > .4 and _lum(bg) < .9:
        c = tuple(int(v) for v in bg)
        for y in range(h):
            for x in range(w):
                r, g, b, a = po[x, y]
                if a and min(r, g, b) > 150:                                 # white and its anti-aliased edge
                    po[x, y] = c + (a,)
    box = out.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox()
    return (out.crop(box) if box else out), True


def img_entry(path, tile=None):
    from PIL import Image
    im = Image.open(path)
    if getattr(im, 'ico', None):
        im = im.ico.getimage(max(im.ico.sizes()))
    im = im.convert('RGBA')
    im.thumbnail((256, 256), Image.LANCZOS)
    im, _ = clear_tile(im, tile)
    im.thumbnail((64, 64), Image.LANCZOS)
    vis = [p for p in im.getdata() if p[3] > 120]
    dk = bool(vis) and sum(_lum(p) < .3 for p in vis) / len(vis) > .4
    buf = io.BytesIO(); im.save(buf, 'PNG', optimize=True)
    w, h = im.size
    return f'0 0 {w} {h}', f'<image width="{w}" height="{h}" href="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}"/>', dk


def svg_dark(inner):
    """True when the logo's own colours are mostly dark (it would vanish on the dark theme)."""
    cols = []
    for c in re.findall(r'(?:fill|stroke)(?:="|:\s*)(#[0-9a-fA-F]{3,6})\b', inner):
        h = c[1:]; h = ''.join(x * 2 for x in h) if len(h) == 3 else h
        cols.append(tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)))
    return bool(cols) and sum(_lum(c) < .25 for c in cols) / len(cols) >= .45


def _sat(rgb):
    r, g, b = rgb; mx, mn = max(rgb), min(rgb)
    return (mx - mn) / 255, (r + g + b) / 765


def accent(path, mode, inner):
    """The logo's main brand colour (most frequent saturated colour) — accent of its app page."""
    from collections import Counter
    cols = Counter()
    if mode == 'img':
        from PIL import Image
        im = Image.open(path)
        if getattr(im, 'ico', None): im = im.ico.getimage(max(im.ico.sizes()))
        im = im.convert('RGBA'); im.thumbnail((48, 48))
        for r, g, b, a in im.getdata():
            if a > 200: cols[(r // 16 * 16, g // 16 * 16, b // 16 * 16)] += 1
    else:
        for h in re.findall(r'#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b', inner):
            if len(h) == 3: h = ''.join(c * 2 for c in h)
            cols[tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))] += 1
    good = [(n, c) for c, n in cols.items() if _sat(c)[0] > .25 and .15 < _sat(c)[1] < .92]
    if not good: return ''
    c = max(good)[1]
    return '#%02x%02x%02x' % c


def build():
    out = {}
    for name, spec in B.items():
        f, mode = spec[0], spec[1]
        opt = spec[2] if len(spec) > 2 else {}
        pfx = 'bx' + re.sub(r'[^a-z0-9]', '', name.lower())
        p = SRC / f
        dk = False
        if mode == 'img':
            vb, inner, dk = img_entry(p, opt.get('tile'))
        else:
            vb, inner = svg_entry(p, pfx, opt.get('vb'), opt.get('recolor'))
            if opt.get('wrap'): inner = f'<g fill="{opt["wrap"]}">{inner}</g>'   # keeps an original black part black in the dark theme
        e = {'vb': vb, 'inner': inner, 'a': opt.get('c') or accent(p, mode, inner)}
        if mode == 'mono':
            e['mono'] = True
            e['c'] = opt.get('c', '')
            if e['c']: dk = _lum(tuple(int(e['c'][i:i + 2], 16) for i in (1, 3, 5))) < .25
        elif mode == 'svg':
            dk = svg_dark(inner)
        if opt.get('dk') is not None: dk = opt['dk']
        if dk: e['dk'] = True
        out[name] = e
    (SEC / 'brands.json').write_text(json.dumps({'brands': out, 'alias': ALIAS}, ensure_ascii=False), encoding='utf-8')
    total = sum(len(v['inner']) for v in out.values())
    print(len(out), 'logos,', total // 1024, 'KB of symbol markup')


if __name__ == '__main__':
    build()
