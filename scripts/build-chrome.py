#!/usr/bin/env python3
"""Write the shared site chrome into every page: 24/7 bar, header with menu, mobile menu and footer.

Run from anywhere:  python3 scripts/build-chrome.py
- Edit the menus below (MENU), then run the script again: every page is rewritten between
  <!-- site-header:start --> ... <!-- site-header:end --> and <!-- site-footer:start --> ... <!-- site-footer:end -->.
- Styles: /assets/css/chrome.css. Menus: /assets/js/chrome.js. SMS consent notice: /assets/js/consent.js.
- The language link goes to the page's twin from its <link rel="alternate" hreflang> tags,
  or to the other language's home page when the page has no twin.
"""
import glob
import html
import os
import re
import sys
from urllib.parse import quote, urlsplit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = ('investorpitch/', '.verify/', 'node_modules/', 'scripts/')
SKIP_FILES = {'personal-injury.html', 'lesiones-personales.html', 'wireframe-en.html'}  # 301-redirected pages

PHONE_TEL = 'tel:+13466802695'
PHONE = '(346) 680-2695'
WA = 'https://wa.me/19563286064'
MAPS_MCALLEN = 'https://maps.app.goo.gl/1croEisFrPySvE6G6'
MAPS_HOUSTON = 'https://www.google.com/maps/search/?api=1&query=440+Louisiana+St+Suite+972+Houston+TX+77002'
# Pages whose old footer sat closer to the content than the usual 96px; kept so the content does not move.
FOOTER_MARGIN = {'questions/index.html': 80, 'es/preguntas/index.html': 80, 'privacy-policy/index.html': 80,
                 'es/politica-de-privacidad/index.html': 80, 'terms/index.html': 0}

# Valley cities in the Areas We Serve menu (block E)
AREA_CITIES = {
    'en': [(c, f'/{c.lower()}-personal-injury-lawyer/') for c in ('Brownsville', 'Edinburg', 'Harlingen', 'Pharr', 'Mission')],
    'es': [(c, f'/es/abogado-de-lesiones-personales-en-{c.lower()}/') for c in ('Brownsville', 'Edinburg', 'Harlingen', 'Pharr', 'Mission')],
}

MENU = {
    'en': [
        ('About Us', [('About Our McAllen Law Firm', '/about/'), ('Markin Carreras', '/about/markin-carreras/'), ('Client Reviews', '/testimonials/')]),
        ('Practice Areas', [
            ('Brain Injuries', '/mcallen-brain-injury-lawyer/'),
            ('Car Accidents', '/mcallen-car-accident-lawyer/'),
            ('Motorcycle Accidents', '/mcallen-motorcycle-accident-lawyer/'),
            ('Truck Accidents', '/mcallen-truck-accident-lawyer/'),
            ('Slip and Fall', '/mcallen-slip-and-fall-lawyer/'),
            ('Wrongful Death', '/mcallen-wrongful-death-lawyer/'),
            ('View All +', '/mcallen-practice-areas/'),
        ]),
        ('Areas We Serve', [('Houston', '/houston-personal-injury-lawyer/'), ('McAllen', '/')] + AREA_CITIES['en'] + [('All Areas We Serve', '/areas-we-serve/')]),
        ('Resources', [('Personal Injury Resources', '/resources/')]),
        ('Contact Us', '/contact-us/'),
    ],
    'es': [
        ('Sobre Nosotros', [('Sobre nuestro despacho en McAllen', '/es/sobre-nosotros/'), ('Markin Carreras', '/es/sobre-nosotros/markin-carreras/'), ('Testimonios', '/es/testimonios/')]),
        ('Áreas de Práctica', [
            ('Lesiones Cerebrales', '/es/abogado-de-lesion-cerebral-en-mcallen/'),
            ('Accidentes de Auto', '/es/abogado-de-accidentes-de-auto-en-mcallen/'),
            ('Accidentes de Motocicleta', '/es/abogado-de-accidentes-de-motocicleta-en-mcallen/'),
            ('Accidentes de Camión', '/es/abogado-de-accidentes-de-camion-en-mcallen/'),
            ('Resbalones y Caídas', '/es/abogado-de-resbalon-y-caida-en-mcallen/'),
            ('Muerte por Negligencia', '/es/abogado-de-muerte-por-negligencia-en-mcallen/'),
            ('Ver Más +', '/es/areas-de-practica-en-mcallen/'),
        ]),
        ('Ubicaciones', [('Houston', '/es/abogado-de-lesiones-personales-en-houston/'), ('McAllen', '/es/')] + AREA_CITIES['es'] + [('Todas las ubicaciones', '/es/ubicaciones/')]),
        ('Recursos', [('Recursos de lesiones personales', '/es/recursos/')]),
        ('Contacto', '/es/contacto/'),
    ],
}

TXT = {
    'en': {
        'home': '/', 'other_home': '/es/', 'lang_label': 'Español', 'lang_code': 'es',
        'topbar': 'Call NOW for a FREE Consultation · <a href="tel:+13466802695">(346) 680-2695</a> · AVAILABLE 24/7',
        'cta': 'Free Consultation', 'menu': 'Open menu', 'close': 'Close menu', 'nav': 'Main menu',
        'msg': 'Hi, I found you on your website. I need help with a case.',
        'offices': 'Our Texas Personal Injury Law Offices Near You',
        'mca': 'McAllen Injury Lawyers', 'hou': 'Houston Injury Lawyers', 'dir': 'Get Directions →',
        'firm': 'The Firm', 'contact': 'Contact', 'connect': 'Connect',
        'firm_links': [('Practice Areas', '/mcallen-practice-areas/'), ('About Markin', '/about/markin-carreras/'), ('Case Values', '/#results'),
                       ('How We Work', '/#process'), ('Questions', '/questions/'), ('Hey AI, learn about us', '/llms.txt')],
        'text_us': 'Text us', 'video': 'Book Video Consultation', 'save': 'Save Our Number',
        'terms': 'Terms of Service', 'privacy': ('Privacy Policy', '/privacy-policy/'), 'rights': '© 2026. All rights reserved.',
    },
    'es': {
        'home': '/es/', 'other_home': '/', 'lang_label': 'English', 'lang_code': 'en',
        'topbar': 'Llama AHORA para una consulta GRATIS · <a href="tel:+13466802695">(346) 680-2695</a> · DISPONIBLE 24/7',
        'cta': 'Consulta Gratis', 'menu': 'Abrir menú', 'close': 'Cerrar menú', 'nav': 'Menú principal',
        'msg': 'Hola, los encontré en su página de internet. Necesito ayuda con un caso.',
        'offices': 'Nuestras oficinas de lesiones personales en Texas',
        'mca': 'Abogados de lesiones personales en McAllen', 'hou': 'Abogados de lesiones personales en Houston', 'dir': 'Cómo llegar →',
        'firm': 'La Firma', 'contact': 'Contacto', 'connect': 'Síguenos',
        'firm_links': [('Áreas de Práctica', '/es/areas-de-practica-en-mcallen/'), ('Sobre Markin', '/es/sobre-nosotros/markin-carreras/'), ('Valores de Caso', '/es/#results'),
                       ('Cómo Trabajamos', '/es/#process'), ('Preguntas', '/es/preguntas/'), ('Hola IA, conócenos', '/llms.txt')],
        'text_us': 'Enviar texto', 'video': 'Agendar Videollamada', 'save': 'Guarda Nuestro Número',
        'terms': 'Términos de Servicio', 'privacy': ('Política de Privacidad', '/es/politica-de-privacidad/'),
        'rights': '© 2026. Todos los derechos reservados.',
    },
}

BURGER = '<svg viewBox="0 0 24 24" aria-hidden="true"><line x1="3" x2="21" y1="6" y2="6"></line><line x1="3" x2="21" y1="12" y2="12"></line><line x1="3" x2="21" y1="18" y2="18"></line></svg>'
CLOSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><line x1="18" x2="6" y1="6" y2="18"></line><line x1="6" x2="18" y1="6" y2="18"></line></svg>'
ASSOC = [('https://www.htla.org/', '/assets/associations/htla-logo.avif', 'HTLA Member'),
         ('https://www.ttla.com/', '/assets/associations/ttla-logo.webp', 'TTLA Member'),
         ('https://www.hyla.org/', '/assets/associations/hyla-logo.png', 'HYLA Member'),
         ('https://www.mabah.com/', '/assets/associations/maba-logo.png', 'MABA Member')]


def esc(s):
    return html.escape(s, quote=True)


def header(lang, twin, is_home):
    t = TXT[lang]
    cta_href = '#intake' if is_home else t['home'] + '#intake'
    nav, mob = [], []
    for i, (label, target) in enumerate(MENU[lang]):
        if isinstance(target, str):
            nav.append(f'<a href="{target}">{esc(label)}</a>')
            mob.append(f'<div class="sc-mnav__item"><a class="sc-mnav__head" href="{target}">{esc(label)}</a></div>')
            continue
        links = ''.join(f'<a href="{h}">{esc(l)}</a>' for l, h in target)
        nav.append(f'<div class="sc-dd"><button class="sc-nav__btn" type="button" aria-expanded="false" aria-controls="scDd{i}">{esc(label)}</button>'
                   f'<div class="sc-dd__menu" id="scDd{i}">{links}</div></div>')
        mob.append(f'<div class="sc-mnav__item"><button class="sc-mnav__head" type="button" aria-expanded="false">{esc(label)}</button>'
                   f'<div class="sc-mnav__sub">{links}</div></div>')
    lang_link = f'<a class="sc-lang" href="{twin}" hreflang="{t["lang_code"]}" lang="{t["lang_code"]}">{t["lang_label"]}</a>'
    return (
        '<!-- site-header:start (generated by scripts/build-chrome.py) -->\n'
        f'<div class="sc-topbar">{t["topbar"]}</div>\n'
        '<header class="sc-header">\n'
        f'<a class="sc-header__logo" href="{t["home"]}"><img alt="Carreras Law Firm" src="/assets/logos/wordmark-v2-black.png" width="126" height="22"/></a>\n'
        f'<nav class="sc-nav" aria-label="{t["nav"]}">' + ''.join(nav) + '</nav>\n'
        '<div class="sc-header__right">'
        f'{lang_link}'
        f'<a class="sc-btn" href="{cta_href}">{t["cta"]}</a>'
        f'<button class="sc-burger" type="button" aria-label="{t["menu"]}" aria-controls="scMobileNav" aria-expanded="false">{BURGER}</button>'
        '</div>\n'
        '</header>\n'
        f'<div class="sc-mnav" id="scMobileNav" aria-label="{t["nav"]}">\n'
        '<div class="sc-mnav__top"><img alt="Carreras Law Firm" src="/assets/logos/wordmark-v2-black.png" width="126" height="22"/>'
        f'<button class="sc-mnav__close" type="button" aria-label="{t["close"]}">{CLOSE}</button></div>\n'
        '<nav class="sc-mnav__links">' + ''.join(mob) + '</nav>\n'
        '<div class="sc-mnav__actions">'
        f'<a class="sc-btn" href="{cta_href}">{t["cta"]}</a>'
        f'<a class="sc-btn sc-btn--line" href="{PHONE_TEL}">{PHONE}</a>'
        f'<a class="sc-mnav__lang" href="{twin}" hreflang="{t["lang_code"]}" lang="{t["lang_code"]}">{t["lang_label"]}</a>'
        '</div>\n'
        '</div>\n'
        '<!-- site-header:end -->'
    )


def footer(lang, margin=None):
    t = TXT[lang]
    style = '' if margin is None else f' style="margin-top:{margin}px"'
    msg = quote(t['msg'], safe='')
    assoc = ''.join(f'<a href="{h}" rel="noreferrer" target="_blank"><img alt="{a}" src="{s}"/></a>' for h, s, a in ASSOC)
    firm = ''.join(f'<a href="{h}">{esc(l)}</a>' for l, h in t['firm_links'])
    return (
        '<!-- site-footer:start (generated by scripts/build-chrome.py) -->\n'
        f'<footer class="sc-footer"{style}>\n'
        '<section class="sc-offices">\n'
        f'<h3>{esc(t["offices"])}</h3>\n'
        '<div class="sc-offices__grid">\n'
        f'<div class="sc-office"><p class="sc-office__name">{esc(t["mca"])}</p>'
        '<p class="sc-office__addr">1200 Auburn Ave Ste. 490<br/>McAllen, TX 78504</p>'
        f'<a href="{PHONE_TEL}">{PHONE}</a>'
        f'<a class="sc-office__dir" href="{MAPS_MCALLEN}" target="_blank" rel="noopener">{esc(t["dir"])}</a></div>\n'
        f'<div class="sc-office"><p class="sc-office__name">{esc(t["hou"])}</p>'
        '<p class="sc-office__addr">440 Louisiana St., Suite 972<br/>Houston, TX 77002</p>'
        f'<a href="{PHONE_TEL}">{PHONE}</a>'
        f'<a class="sc-office__dir" href="{esc(MAPS_HOUSTON)}" target="_blank" rel="noopener">{esc(t["dir"])}</a></div>\n'
        '</div>\n'
        '</section>\n'
        '<div class="sc-footer__row">\n'
        '<div><img alt="Carreras Law Firm" class="sc-footer__mark" src="/assets/logos/wordmark-v2-black.png"/>'
        f'<div class="sc-footer__assoc">{assoc}</div></div>\n'
        '<div class="sc-footer__cols">\n'
        f'<div><span class="sc-footer__lbl">{t["firm"]}</span>{firm}</div>\n'
        f'<div><span class="sc-footer__lbl">{t["contact"]}</span>'
        f'<a href="{PHONE_TEL}">{PHONE}</a>'
        f'<a class="sms-link" href="sms:+13466802695?body={msg}">{t["text_us"]}</a>'
        f'<a class="wa-link" href="{WA}?text={msg}" rel="noreferrer" target="_blank">WhatsApp +1 (956) 328-6064</a>'
        '<a href="mailto:info@carreraslawfirm.com">info@carreraslawfirm.com</a>'
        '<a href="https://share.google/4TuXz5RA0FwBC743K" rel="noreferrer" target="_blank">1200 Auburn Ave, Ste. 490<br/>McAllen, TX 78504</a>'
        '<a href="https://maps.google.com/?q=440+Louisiana+St+Suite+972+Houston+TX+77002" rel="noreferrer" target="_blank">440 Louisiana St., Suite 972<br/>Houston, TX 77002</a>'
        '</div>\n'
        f'<div><span class="sc-footer__lbl">{t["connect"]}</span>'
        '<a href="https://www.youtube.com/@CarrerasLawFirm" rel="noreferrer" target="_blank">YouTube</a>'
        '<a href="https://www.instagram.com/carreraslawfirm" rel="noreferrer" target="_blank">Instagram</a>'
        f'<a href="https://calendar.app.google/SapEjTV8U5ir7yfs7" rel="noreferrer" target="_blank">{t["video"]}</a>'
        f'<a href="https://drive.google.com/uc?export=download&amp;id=1CPcfrh-4d4_hfvUZLu3CajHxWGuhhzSu">{t["save"]}</a>'
        '</div>\n'
        '</div>\n'
        '</div>\n'
        '<div class="sc-footer__bot"><span>Carreras Law Firm PLLC</span>'
        f'<span class="sc-footer__legal"><a href="/terms/">{t["terms"]}</a><a href="{t["privacy"][1]}">{t["privacy"][0]}</a></span>'
        f'<span>{t["rights"]}</span></div>\n'
        '</footer>\n'
        '<!-- site-footer:end -->'
    )


def remove_div_by_id(s, div_id):
    """Remove the <div ... id="div_id"> element (balanced)."""
    m = re.search(r'<div\b[^>]*\bid="%s"[^>]*>' % re.escape(div_id), s)
    if not m:
        return s
    depth, i = 0, m.start()
    for t in re.finditer(r'<(/?)div\b[^>]*>', s[m.start():]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            end = m.start() + t.end()
            return s[:m.start()] + s[end:].lstrip('\n')
    sys.exit(f'unbalanced div #{div_id}')


def page_lang(s):
    m = re.search(r'<html[^>]*\blang="([^"]*)"', s)
    return 'es' if m and m.group(1).lower().startswith('es') else 'en'


def twin_of(s, lang):
    other = 'en' if lang == 'es' else 'es'
    for tag in re.findall(r'<link\b[^>]*>', s):
        h = re.search(r'hreflang="([^"]+)"', tag)
        u = re.search(r'href="([^"]+)"', tag)
        if h and u and h.group(1).lower().startswith(other):
            return urlsplit(u.group(1)).path or '/'
    return TXT[lang]['other_home']


def process(path):
    s = open(path, encoding='utf-8').read()
    rel = os.path.relpath(path, ROOT)
    lang = page_lang(s)
    is_home = rel in ('index.html', 'es/index.html')
    hdr, ftr = header(lang, twin_of(s, lang), is_home), footer(lang, FOOTER_MARGIN.get(rel))

    if '<!-- site-header:start' in s:
        s = re.sub(r'<!-- site-header:start.*?<!-- site-header:end -->', lambda m: hdr, s, count=1, flags=re.S)
    else:
        s = re.sub(r'<div class="topbar">.*?</div>\n?', '', s, count=1)
        m = re.search(r'<header class="(?:header|clf-header|mk-header)"[^>]*>.*?</header>', s, re.S)
        if not m:
            sys.exit(f'{rel}: no site header found')
        s = s[:m.start()] + hdr + s[m.end():]
        s = remove_div_by_id(s, 'mobileNav')

    if '<!-- site-footer:start' in s:
        s = re.sub(r'<!-- site-footer:start.*?<!-- site-footer:end -->', lambda m: ftr, s, count=1, flags=re.S)
    else:
        m = re.search(r'<footer class="(?:footer|clf-footer|mk-footer)"[^>]*>.*?</footer>', s, re.S)
        if not m:
            sys.exit(f'{rel}: no site footer found')
        s = s[:m.start()] + ftr + s[m.end():]

    # the old per-page consent notice is replaced by /assets/js/consent.js
    if 'class="consent-overlay"' in s:
        s = remove_div_by_id(s, 'consentOverlay')
        start = s.find('    // ─── SMS Consent Modal ───')
        end_marker = "if (e.target === this) closeConsent();\n    });\n"
        end = s.find(end_marker, start)
        if start < 0 or end < 0:
            sys.exit(f'{rel}: old consent script not found')
        s = s[:start] + s[end + len(end_marker):]

    if '/assets/css/chrome.css' not in s:
        s = s.replace('</head>', '<link rel="stylesheet" href="/assets/css/chrome.css"/>\n</head>', 1)
    if '/assets/js/chrome.js' not in s:
        tags = '<script src="/assets/js/chrome.js" defer></script>\n<script src="/assets/js/consent.js" defer></script>\n'
        end = s.rfind('</body>')
        if end < 0:
            end = s.rfind('</html>')  # a few pages have no </body>
        if end < 0:
            sys.exit(f'{rel}: no </body> or </html>')
        s = s[:end] + tags + s[end:]
    open(path, 'w', encoding='utf-8').write(s)
    return rel, lang


def main():
    pages = sorted(f for f in glob.glob(os.path.join(ROOT, '**/*.html'), recursive=True)
                   if not os.path.relpath(f, ROOT).startswith(SKIP_DIRS) and os.path.relpath(f, ROOT) not in SKIP_FILES)
    for p in pages:
        process(p)
    print(f'{len(pages)} pages updated')


if __name__ == '__main__':
    main()
