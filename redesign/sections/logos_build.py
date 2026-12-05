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
 'Notion': ('notion.svg', 'svg', {'wrap': '#000'}), 'Slack': ('slack.svg', 'svg'), 'HubSpot': ('hubspot.si.svg', 'mono', {'c': '#FF7A59'}),
 'Pipedrive': ('pipedrive.png', 'img'), 'Stripe': ('stripe.si.svg', 'mono', {'c': '#635BFF'}),
 'Przelewy24': ('przelewy24.svg', 'svg'), 'PayU': ('payu.png', 'img'), 'BLIK': ('blik.webp', 'img'),
 'WooCommerce': ('woocommerce.png', 'img'), 'Shopify': ('shopify.svg', 'svg'), 'WordPress': ('wordpress.svg', 'svg'),
 'Make': ('make.png', 'img'), 'n8n': ('n8n.svg', 'svg'), 'Zapier': ('zapier.si.svg', 'mono', {'c': '#FF4F00'}),
 'OpenAI': ('openai.svg', 'svg', {'recolor': {'black': 'currentColor', '#000': 'currentColor', '#000000': 'currentColor'}}), 'Claude': ('claude.svg', 'svg'), 'ElevenLabs': ('elevenlabs.si.svg', 'mono', {'c': ''}),
 'Supabase': ('supabase.svg', 'svg'), 'Cloudflare': ('cloudflare.svg', 'svg'), 'Airtable': ('airtable.svg', 'svg', {'vb': '0 0 178 148'}),
    'Blender': ('blender.svg', 'svg'), 'Three.js': ('threejs.svg', 'svg', {'recolor': {'#000': 'currentColor'}}), 'WebGL': ('webgl.svg', 'svg'),
    'AutoCAD': ('autocad.svg', 'svg'), 'Remotion': ('remotion.svg', 'svg'),
 'Calendly': ('calendly.svg', 'svg'),
 'Viber': ('viber.si.svg', 'mono', {'c': '#7360F2'}), 'SMSAPI': ('smsapi.png', 'img'), 'Twilio': ('twilio.svg', 'svg'),
 'Microsoft Teams': ('microsoft-teams.svg', 'svg'), 'Aircall': ('aircall.png', 'img'), 'LinkedIn': ('linkedin.svg', 'svg'),
 'Salesforce': ('salesforce.svg', 'svg'), 'Zoho CRM': ('zoho.svg', 'svg', {'vb': '0 0 1024 362'}), 'Bitrix24': ('bitrix24.png', 'img'),
 'monday.com': ('monday.png', 'img'), 'ActiveCampaign': ('activecampaign.webp', 'img'), 'Mailchimp': ('mailchimp.png', 'img'),
 'Klaviyo': ('klaviyo.png', 'img'), 'Intercom': ('intercom.si.svg', 'mono', {'c': ''}), 'Zendesk': ('zendesk.si.svg', 'mono', {'c': '#03363D'}),
 'ClickUp': ('clickup.svg', 'svg'), 'Trello': ('trello.svg', 'svg'), 'Google Gemini': ('gemini.svg', 'svg'),
 'Allegro': ('allegro.png', 'img'), 'BaseLinker': ('baselinker.png', 'img'), 'Shoper': ('shoper.png', 'img'), 'IdoSell': ('idosell.png', 'img'),
 'PrestaShop': ('prestashop.si.svg', 'mono', {'c': '#DF0067'}), 'Magento (Adobe Commerce)': ('magento.svg', 'svg', {'vb': '0 0 44 51'}),
 'Wix': ('wix.si.svg', 'mono', {'c': ''}), 'Webflow': ('webflow.svg', 'svg'), 'OLX': ('olx.png', 'img'), 'Amazon': ('amazon.svg', 'svg'),
 'PayPal': ('paypal.svg', 'svg'), 'Tpay': ('tpay.png', 'img'), 'Klarna': ('klarna.png', 'img'), 'Revolut Business': ('revolut.si.svg', 'mono', {'c': ''}),
 'Apple Pay': ('applepay.si.svg', 'mono', {'c': ''}), 'Google Pay': ('googlepay.si.svg', 'mono', {'c': ''}), 'SumUp': ('sumup.png', 'img'),
 'InPost': ('inpost.png', 'img'), 'DPD': ('dpd.png', 'img'), 'DHL': ('dhl.svg', 'svg'), 'GLS': ('gls.svg', 'svg'),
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
 'PWA': ('pwa.si.svg', 'mono', {'c': '#5A0FC8'}), 'Higgsfield': ('higgsfield.png', 'img'), 'FLUX': ('flux.svg', 'svg'),
}
ALIAS = {'Dysk Google': 'Google Drive', 'Gmail API': 'Gmail', 'Alerty w Telegramie': 'Telegram', 'Search Console': 'Google Search Console',
         'Gemini': 'Google Gemini', 'Magento': 'Magento (Adobe Commerce)', 'Zoho': 'Zoho CRM', 'Mistral': 'Mistral AI',
         'Comarch Optima': 'Comarch ERP Optima', 'Subiekt': 'Subiekt nexo', 'Google Business Profile': 'Profil Firmy w Google', 'Excel': 'Microsoft Excel'}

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
    if root.get('fill') and root.get('fill') != 'none':
        inner = f'<g fill="{esc(root.get("fill"))}">{inner}</g>'
    return re.sub(r'[\d.]+', lambda m: m.group(0), vb.replace(',', ' ')), inner


def img_entry(path):
    from PIL import Image
    im = Image.open(path)
    if getattr(im, 'ico', None):
        im = im.ico.getimage(max(im.ico.sizes()))
    im = im.convert('RGBA')
    im.thumbnail((64, 64), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, 'PNG', optimize=True)
    w, h = im.size
    return f'0 0 {w} {h}', f'<image width="{w}" height="{h}" href="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}"/>'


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
        if mode == 'img':
            vb, inner = img_entry(p)
        else:
            vb, inner = svg_entry(p, pfx, opt.get('vb'), opt.get('recolor'))
            if opt.get('wrap'): inner = f'<g fill="{opt["wrap"]}">{inner}</g>'   # keeps an original black part black in the dark theme
        e = {'vb': vb, 'inner': inner, 'a': opt.get('c') or accent(p, mode, inner)}
        if mode == 'mono':
            e['mono'] = True
            e['c'] = opt.get('c', '')
        out[name] = e
    (SEC / 'brands.json').write_text(json.dumps({'brands': out, 'alias': ALIAS}, ensure_ascii=False), encoding='utf-8')
    total = sum(len(v['inner']) for v in out.values())
    print(len(out), 'logos,', total // 1024, 'KB of symbol markup')


if __name__ == '__main__':
    build()
