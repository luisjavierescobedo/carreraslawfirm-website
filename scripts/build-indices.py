#!/usr/bin/env python3
"""Block 3B: builds the 10 index pages (EN + ES) of the SEO map v8.

    /mcallen-practice-areas/            <-> /es/areas-de-practica-en-mcallen/
    /rio-grande-valley-practice-areas/  <-> /es/areas-de-practica-en-el-valle/
    /areas-we-serve/                    <-> /es/ubicaciones/
    /resources/                         <-> /es/recursos/
    /contact-us/                        <-> /es/contacto/

URLs, titles, H1 and H2 come from SYS-26.12.7-LE-New-Sitemap-URLs-H1-v8.pdf.
Card texts are the ones already on the site (the old /practice-areas/ index, the home page),
so nothing new is claimed. Run it, then run scripts/build-chrome.py to add the header, the
24/7 bar and the footer:

    python3 scripts/build-indices.py && python3 scripts/build-chrome.py
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.carreraslawfirm.com'
TEL = 'tel:+13466802695'
PHONE = '(346) 680-2695'
MAPS_MCALLEN = 'https://maps.app.goo.gl/1croEisFrPySvE6G6'
MAP_EMBED_MCALLEN = 'https://www.google.com/maps?q=1200+Auburn+Ave+Ste+490,+McAllen,+TX+78504&amp;output=embed'
MAPS_HOUSTON = 'https://www.google.com/maps/dir/?api=1&amp;destination=440+Louisiana+St+Suite+972+Houston+TX+77002'
MAP_EMBED_HOUSTON = 'https://www.google.com/maps?q=440+Louisiana+St+Suite+972,+Houston,+TX+77002&amp;output=embed'


def read(rel):
    return open(os.path.join(ROOT, rel), encoding='utf-8').read()


def write(rel, s):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(s)


def e(s):
    return html.escape(s, quote=True)


def between(s, start, end, include_end=True):
    i = s.index(start)
    j = s.index(end, i)
    return s[i:j + (len(end) if include_end else 0)]


# ── Pieces reused from the live pages ──────────────────────────────────────────
HOME = {'en': read('index.html'), 'es': read('es/index.html')}
GTM_HEAD = between(HOME['en'], '<!-- Google Tag Manager -->', '<!-- End Google Tag Manager -->')
GTM_BODY = between(HOME['en'], '<!-- Google Tag Manager (noscript) -->', '<!-- End Google Tag Manager -->')

OLD_VALLEY = 'practice-areas/index.html'
VALLEY_JSON = 'scripts/data/valley-index.json'  # cards of the old /practice-areas/ index, kept to re-run the build


def _valley_from_html(src):
    cards = []
    for m in re.finditer(r'<a class="pa-card"([^>]*)>(.*?)</a>', src, re.S):
        attrs, body = m.group(1), m.group(2)
        g = lambda pat: re.search(pat, body, re.S)
        h3 = g(r'<h3 data-en="([^"]*)" data-es="([^"]*)"')
        p = g(r'<p data-en="([^"]*)" data-es="([^"]*)"')
        meta = g(r'class="pa-card__meta" data-en="([^"]*)" data-es="([^"]*)"')
        u = lambda a, b: {'en': html.unescape(a), 'es': html.unescape(b)}
        cards.append({
            'href': {'en': '/practice-areas/' + re.search(r'data-href-en="([^"]+)"', attrs).group(1),
                     'es': '/practice-areas/' + re.search(r'data-href-es="([^"]+)"', attrs).group(1)},
            'title': u(*h3.groups()), 'text': u(*p.groups()), 'meta': u(*meta.groups()) if meta else None})
    intro = re.search(r'<section class="ghero">.*?<p data-en="([^"]*)" data-es="([^"]*)"', src, re.S)
    return {'css': between(src, '<style>', '</style>'), 'cards': cards,
            'intro': {'en': html.unescape(intro.group(1)), 'es': html.unescape(intro.group(2))}}


if os.path.exists(os.path.join(ROOT, OLD_VALLEY)):
    VDATA = _valley_from_html(read(OLD_VALLEY))
    write(VALLEY_JSON, json.dumps(VDATA, ensure_ascii=False, indent=1))
else:
    VDATA = json.loads(read(VALLEY_JSON))
BASE_CSS = VDATA['css']

EXTRA_CSS = '''<style>
  .ghero .idx-h1{font-family:var(--body);font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--klein);line-height:1.4;margin:0 0 16px;max-width:none}
  .ghero .ghero__title{font-family:var(--display);font-weight:600;letter-spacing:-0.03em;line-height:1.05;margin:0;font-size:clamp(36px,5vw,60px);max-width:18ch;color:var(--ink)}
  .idx-sec{padding:48px 0 8px}
  .idx-sec h2{font-size:clamp(28px,3.6vw,40px);margin:0 0 14px;max-width:24ch}
  .idx-sec > p{font-size:17px;color:var(--ink-60);max-width:62ch;line-height:1.5;margin:0 0 10px}
  .idx-sec .pa-grid{padding:24px 0 0}
  .pa-card--static{cursor:default}
  .pa-card--static:hover{transform:none;box-shadow:none}
  .pa-card--static h3{color:var(--ink)}
  .idx-list{list-style:none;margin:20px 0 0;padding:0;columns:3;column-gap:32px}
  .idx-list li{break-inside:avoid;border-bottom:1px solid var(--ink-10);padding:12px 0;font-family:var(--display);font-weight:500;font-size:14px;letter-spacing:.04em;text-transform:uppercase}
  .idx-list a{color:var(--klein)} .idx-list a:hover{color:var(--klein-hover)}
  .idx-list span{color:var(--ink-60)}
  @media(max-width:900px){.idx-list{columns:2}}
  @media(max-width:560px){.idx-list{columns:1}}
  .res-list{list-style:none;margin:16px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:0 32px}
  .res-list li{border-bottom:1px solid var(--ink-10);padding:14px 0;font-size:16px;line-height:1.4}
  .res-list a{color:var(--klein);font-weight:500} .res-list a:hover{color:var(--klein-hover)}
  .res-list small{display:block;color:var(--ink-60);font-size:14px;margin-top:2px}
  @media(max-width:720px){.res-list{grid-template-columns:1fr}}
  .idx-sec > h3{font-size:22px;margin:28px 0 0}
  .idx-note{font-size:13px;color:var(--ink-40);margin:28px 0 0}
  .idx-toc{display:flex;flex-wrap:wrap;gap:8px 20px;margin:24px 0 0;padding:0;list-style:none;font-size:14px}
  .idx-toc a{color:var(--klein)}
  .loc-grid{display:grid;grid-template-columns:1.25fr 1fr;gap:18px;padding:44px 0 0}
  @media(max-width:860px){.loc-grid{grid-template-columns:1fr}}
  .loc-card{background:#fff;border:1px solid var(--cream-3);border-radius:18px;padding:28px;display:flex;flex-direction:column;gap:12px}
  .loc-card__name a,.tx-office__city a{color:inherit;text-decoration:none}.loc-card__name a:hover,.tx-office__city a:hover{text-decoration:underline}
  .loc-card__name{font-family:var(--display);font-weight:600;font-size:23px;letter-spacing:-0.03em;color:var(--klein);margin:0}
  .loc-card__addr{font-size:16px;color:var(--ink);line-height:1.45;margin:0}
  .loc-card__tel{font-family:var(--display);font-weight:600;font-size:18px;color:var(--ink)}
  .loc-card__map{width:100%;height:260px;border:0;border-radius:14px;background:var(--cream-2)}
  .loc-card--main .loc-card__map{height:340px}
  .loc-card .btn{align-self:flex-start}
  .city-lbl{font-family:var(--display);font-weight:600;font-size:clamp(22px,2.6vw,28px);letter-spacing:-0.03em;margin:56px 0 0}
  .city-grid{list-style:none;margin:18px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:0 32px}
  .city-grid li{border-bottom:1px solid var(--ink-10);padding:14px 0;font-family:var(--display);font-weight:500;font-size:15px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-60)}
  .city-grid a{color:var(--klein)}
  @media(max-width:720px){.city-grid{grid-template-columns:repeat(2,1fr)}}
  .article .cta-band{margin-top:56px}
  .tx-office{margin:18px 0 0;background:#fff;border:1px solid var(--cream-3);border-left:6px solid var(--klein);border-radius:18px;padding:32px;display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap}
  .tx-office__eyebrow{font-family:var(--display);font-weight:500;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--klein);margin:0}
  .tx-office__city{font-family:var(--display);font-weight:600;font-size:clamp(30px,4vw,44px);letter-spacing:-0.03em;line-height:1;color:var(--ink);margin:8px 0 12px}
  .tx-office__addr{font-size:17px;line-height:1.45;color:var(--ink);margin:0}
  .tx-office__act{display:flex;flex-direction:column;align-items:flex-start;gap:12px}
  .tx-office__tel{font-family:var(--display);font-weight:600;font-size:22px;color:var(--ink)}
  .cta-band .cta-band__title{font-family:var(--display);font-weight:600;letter-spacing:-0.03em;line-height:1.05;color:var(--cream);font-size:clamp(26px,3.6vw,38px);margin:0 0 12px}
</style>'''


def head(lang, title, desc, url_en, url_es, extra_css=''):
    me = url_en if lang == 'en' else url_es
    return f'''<!DOCTYPE html>
<html lang="{'en-US' if lang == 'en' else 'es-MX'}">
<head>
{GTM_HEAD}
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>{e(title)}</title>
<meta content="{e(desc)}" name="description"/>
<link href="{SITE}{me}" rel="canonical"/>
<link href="{SITE}{url_en}" hreflang="en-US" rel="alternate"/>
<link href="{SITE}{url_es}" hreflang="es-MX" rel="alternate"/>
<link href="{SITE}{url_en}" hreflang="x-default" rel="alternate"/>
<meta content="website" property="og:type"/>
<meta content="Carreras Law Firm" property="og:site_name"/>
<meta content="{e(title)}" property="og:title"/>
<meta content="{e(desc)}" property="og:description"/>
<meta content="{SITE}{me}" property="og:url"/>
<meta content="{SITE}/assets/logos/logomark-v1-black.png" property="og:image"/>
<meta content="{'en_US' if lang == 'en' else 'es_MX'}" property="og:locale"/>
<meta content="{'es_MX' if lang == 'en' else 'en_US'}" property="og:locale:alternate"/>
<link href="/assets/profile/profile-blue-logomark.png" rel="icon" type="image/png"/>
<link href="https://fonts.googleapis.com" rel="preconnect"/>
<link crossorigin="" href="https://fonts.gstatic.com" rel="preconnect"/>
<link href="https://api.fontshare.com/v2/css?f[]=general-sans@400,500,600&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&amp;display=swap" rel="stylesheet"/>
{extra_css or (BASE_CSS + chr(10) + EXTRA_CSS)}
</head>
<body>
{GTM_BODY}
<!-- site-header:start (filled by scripts/build-chrome.py) -->
<!-- site-header:end -->
'''


FOOT = '''<!-- site-footer:start (filled by scripts/build-chrome.py) -->
<!-- site-footer:end -->
</body>
</html>
'''


def crumbs(lang, label):
    home, home_lbl = ('/', 'Home') if lang == 'en' else ('/es/', 'Inicio')
    return (f'<nav aria-label="breadcrumb" class="breadcrumb"><a href="{home}">{home_lbl}</a>'
            f'<span class="sep">/</span><span style="color:var(--ink-60)">{e(label)}</span></nav>')


def hero(h1, title, intro):
    p = f'<p>{intro}</p>' if intro else ''
    return f'<section class="ghero"><h1 class="idx-h1">{e(h1)}</h1><p class="ghero__title">{e(title)}</p>{p}</section>'


def cta(lang):
    # Same blue band as the end of the home page (and Testimonials), in each language.
    # The title is a <p>, not an <h2>, so the page keeps only the H2s from the sitemap map.
    if lang == 'en':
        t, p, b, h = ('Talk to a McAllen Personal Injury Lawyer Today',
                      'One call. No commitment. Free consultation. Same-day response guaranteed.',
                      'Get My Free Consultation →', '/contact-us/')
    else:
        t, p, b, h = ('Habla hoy con un abogado de lesiones personales en McAllen',
                      'Una llamada. Sin compromiso. Consulta gratuita. Respuesta el mismo día garantizada.',
                      'Consulta Gratuita →', '/es/contacto/')
    return (f'<div class="cta-band"><p class="cta-band__title">{t}</p><p>{p}</p>'
            f'<a class="btn btn--secondary-light" href="{h}" style="font-size:17px;padding:18px 32px;"><span>{b}</span></a></div>')


def card(title, text, href=None, meta=None, more='Read more'):
    m = f'<span class="pa-card__meta">{e(meta)}</span>' if meta else ''
    if href:
        return (f'<a class="pa-card" href="{href}"><h3>{e(title)}</h3><p>{e(text)}</p>{m}'
                f'<span class="more">{more} →</span></a>')
    return f'<div class="pa-card pa-card--static"><h3>{e(title)}</h3><p>{e(text)}</p>{m}</div>'


def idx_list(items):
    li = ''.join(f'<li><a href="{h}">{e(t)}</a></li>' if h else f'<li><span>{e(t)}</span></li>' for t, h in items)
    return f'<ul class="idx-list">{li}</ul>'


VALLEY = VDATA['cards']


def vkey(href):  # 'car-accident-lawyer.html' for both the old and the block 4 URL of a Valley page
    name = href.strip('/').rsplit('/', 1)[-1]
    return name[len('rio-grande-valley-'):] + '.html' if name.startswith('rio-grande-valley-') else name


V = {vkey(c['href']['en']): c for c in VALLEY}  # keyed by the old EN file name


def vtext(key, lang):
    return V[key]['text'][lang]


# ── 1 · McAllen Practice Areas ────────────────────────────────────────────────
PA = '/practice-areas/'
MCALLEN = [  # (EN label, ES label, EN href, ES href) — map v8 order; None = no McAllen page yet
    ('Personal Injury', 'Lesiones personales', '/', '/es/'),
    ('Brain Injury', 'Lesión cerebral', '/mcallen-brain-injury-lawyer/', '/es/abogado-de-lesion-cerebral-en-mcallen/'),
    ('Car Accident', 'Accidentes de auto', '/mcallen-car-accident-lawyer/', '/es/abogado-de-accidentes-de-auto-en-mcallen/'),
    ('Catastrophic Injury', 'Lesiones catastróficas', '/mcallen-catastrophic-injury-lawyer/', '/es/abogado-de-lesiones-catastroficas-en-mcallen/'),
    ('Construction Accident', 'Accidentes de construcción', '/mcallen-construction-accident-lawyer/', '/es/abogado-de-accidentes-de-construccion-en-mcallen/'),
    ('Dog Bite', 'Mordida de perro', '/mcallen-dog-bite-lawyer/', '/es/abogado-de-mordida-de-perro-en-mcallen/'),
    ('Dram Shop', 'Ley de bares (dram shop)', '/mcallen-dram-shop-lawyer/', '/es/abogado-de-ley-de-bares-en-mcallen/'),
    ('Medical Malpractice', 'Negligencia médica', '/mcallen-medical-malpractice-lawyer/', '/es/abogado-de-negligencia-medica-en-mcallen/'),
    ('Motorcycle Accident', 'Accidentes de motocicleta', '/mcallen-motorcycle-accident-lawyer/', '/es/abogado-de-accidentes-de-motocicleta-en-mcallen/'),
    ('Pedestrian Accident', 'Accidentes de peatón', '/mcallen-pedestrian-accident-lawyer/', '/es/abogado-de-accidentes-de-peaton-en-mcallen/'),
    ('Premises Liability', 'Responsabilidad de predios', '/mcallen-premises-liability-lawyer/', '/es/abogado-de-responsabilidad-de-predios-en-mcallen/'),
    ('Slip and Fall', 'Resbalón y caída', '/mcallen-slip-and-fall-lawyer/', '/es/abogado-de-resbalon-y-caida-en-mcallen/'),
    ('Truck Accident', 'Accidentes de camión', '/mcallen-truck-accident-lawyer/', '/es/abogado-de-accidentes-de-camion-en-mcallen/'),
    ('Uber and Lyft Accident', 'Accidentes de Uber y Lyft', '/mcallen-uber-lyft-accident-lawyer/', '/es/abogado-de-accidentes-de-uber-y-lyft-en-mcallen/'),
    ("Workers' Compensation", 'Compensación laboral', '/mcallen-workers-compensation-lawyer/', '/es/abogado-de-compensacion-laboral-en-mcallen/'),
    ('Wrongful Death', 'Muerte por negligencia', '/mcallen-wrongful-death-lawyer/', '/es/abogado-de-muerte-por-negligencia-en-mcallen/'),
]
M = {r[0]: r for r in MCALLEN}
# the 8 featured cards of the map; texts from the old Valley index (home hero for Personal Injury)
FEATURED = [
    ('Personal Injury', 'Personal Injury', 'Lesiones personales',
     {'en': 'We handle personal injury cases on contingency. You pay nothing unless we win.',
      'es': 'No pagas nada a menos que ganemos. Una llamada, respuesta el mismo día.'}),
    ('Car Accident', 'Car Accidents', 'Accidentes de auto', 'car-accident-lawyer.html'),
    ('Truck Accident', 'Truck Accidents', 'Accidentes de camión', 'truck-accident-lawyer.html'),
    ('Motorcycle Accident', 'Motorcycle Accidents', 'Accidentes de motocicleta', 'motorcycle-accident-lawyer.html'),
    ('Slip and Fall', 'Slip and Fall', 'Resbalón y caída', 'slip-and-fall-lawyer.html'),
    ('Dog Bite', 'Dog Bites', 'Mordida de perro', 'dog-bite-lawyer.html'),
    ("Workers' Compensation", "Workers' Compensation", 'Compensación laboral', 'workers-compensation-lawyer.html'),
    ('Wrongful Death', 'Wrongful Death', 'Muerte por negligencia', 'wrongful-death-lawyer.html'),
]


def page_mcallen(lang):
    en = lang == 'en'
    t = (('McAllen Personal Injury Practice Areas - Carreras Law Firm',
          'All the personal injury cases Carreras Law Firm handles in McAllen, TX: car, truck and motorcycle accidents, slip and fall, wrongful death and more. Free consultation. (346) 680-2695.')
         if en else
         ('Áreas de práctica de lesiones personales en McAllen - Carreras Law Firm',
          'Todos los casos de lesiones personales que lleva Carreras Law Firm en McAllen, TX: choques de auto, camión y moto, resbalones, muerte por negligencia y más. Consulta gratis. (346) 680-2695.'))
    cards = []
    for key, en_t, es_t, src in FEATURED:
        href = M[key][2 if en else 3]
        text = src[lang] if isinstance(src, dict) else vtext(src, lang)
        cards.append(card(en_t if en else es_t, text, href, more='Read more' if en else 'Ver más'))
    items = [((r[0] if en else r[1]), r[2 if en else 3]) for r in MCALLEN]
    intro = ('Personal injury across McAllen, Brownsville and the Rio Grande Valley. If you got hurt because of someone else, this is our territory. Free consultation in English or Spanish.'
             if en else
             'Lesiones personales en McAllen, Brownsville y el Valle del Río Grande. Si te lastimaste por culpa de alguien más, este es nuestro territorio. Consulta gratis en español o inglés.')
    body = (
        '<div class="article">'
        + crumbs(lang, 'McAllen Practice Areas' if en else 'Áreas de práctica en McAllen')
        + hero('McAllen Practice Areas' if en else 'Áreas de práctica en McAllen',
               'The cases we handle in McAllen' if en else 'Los casos que llevamos en McAllen', '')
        + '<section class="idx-sec"><h2>' + ('We Handle All Personal Injury Cases in McAllen, Texas' if en else
                                              'Llevamos todo tipo de casos de lesiones personales en McAllen, Texas') + '</h2>'
        + f'<p>{e(intro)}</p><div class="pa-grid">' + ''.join(cards) + '</div></section>'
        + '<section class="idx-sec"><h2>' + ('All Practice Areas' if en else 'Todas las áreas de práctica') + '</h2>'
        + idx_list(items) + '</section>'
        + cta(lang) + '</div>\n')
    return head(lang, *t, '/mcallen-practice-areas/', '/es/areas-de-practica-en-mcallen/') + body + FOOT


# ── 2 · Rio Grande Valley Practice Areas (the old /practice-areas/ index) ─────
def page_valley(lang):
    en = lang == 'en'
    intro = VDATA['intro'][lang]
    t = (('Rio Grande Valley Practice Areas - Carreras Law Firm',
          '15 practice areas we handle across the Rio Grande Valley: car and truck accidents, wrongful death, catastrophic injuries, premises liability and more. Free consultation in English or Spanish.')
         if en else
         ('Áreas de práctica en el Valle de Texas - Carreras Law Firm',
          '15 áreas de práctica en el Valle del Río Grande: choques de auto y camión, muerte por negligencia, lesiones catastróficas, responsabilidad de predios y más. Consulta gratis en español o inglés.'))
    cards = ''.join(card(c['title'][lang], c['text'][lang], c['href'][lang], c['meta'][lang] if c['meta'] else None,
                         'Read more' if en else 'Ver más') for c in VALLEY)
    items = [(c['title'][lang], c['href'][lang]) for c in sorted(VALLEY, key=lambda c: c['title'][lang].lower())]
    body = (
        '<div class="article">'
        + crumbs(lang, 'Rio Grande Valley Practice Areas' if en else 'Áreas de práctica en el Valle')
        + hero('Rio Grande Valley Practice Areas' if en else 'Áreas de práctica en el Valle de Texas',
               'The cases we handle in the Valley' if en else 'Los casos que llevamos en el Valle', '')
        + '<section class="idx-sec"><h2>' + ('We Handle All Personal Injury Cases in the Rio Grande Valley' if en else
                                              'Llevamos todo tipo de casos de lesiones personales en el Valle de Texas') + '</h2>'
        + f'<p>{e(intro)}</p><div class="pa-grid">{cards}</div></section>'
        + '<section class="idx-sec"><h2>' + ('All Practice Areas' if en else 'Todas las áreas de práctica') + '</h2>'
        + idx_list(items) + '</section>'
        + cta(lang) + '</div>\n')
    return head(lang, *t, '/rio-grande-valley-practice-areas/', '/es/areas-de-practica-en-el-valle/') + body + FOOT


# ── 3 · Areas We Serve / Ubicaciones ──────────────────────────────────────────
CITIES = ['Brownsville', 'Edinburg', 'Harlingen', 'Mission', 'Pharr', 'Weslaco', 'San Juan', 'Starbase']


def page_areas(lang):
    en = lang == 'en'
    t = (('Areas We Serve in Texas - Carreras Law Firm',
          'Carreras Law Firm represents injury victims across Texas from offices in McAllen and Houston, including the whole Rio Grande Valley. Call (346) 680-2695.')
         if en else
         ('Ubicaciones en Texas - Carreras Law Firm',
          'Carreras Law Firm representa a víctimas de accidentes en todo Texas, con oficinas en McAllen y Houston y en todo el Valle. Llama al (346) 680-2695.'))
    intro = ('Carreras Law Firm represents injury victims across Texas, with offices in McAllen and Houston.'
             if en else
             'Carreras Law Firm representa a víctimas de accidentes en todo Texas, con oficinas en McAllen y Houston.')
    dirs = 'Get Directions' if en else 'Cómo llegar'
    mca = 'McAllen Injury Lawyers' if en else 'Abogados de lesiones personales en McAllen'
    hou = 'Houston Injury Lawyers' if en else 'Abogados de lesiones personales en Houston'
    def city_href(c):  # a city links to its page once it is published (block E)
        slug = c.lower().replace(' ', '-')
        u = f'/{slug}-personal-injury-lawyer/' if en else f'/es/abogado-de-lesiones-personales-en-{slug}/'
        return u if os.path.exists(os.path.join(ROOT, u.strip('/'), 'index.html')) else None
    cities = [('McAllen', '/' if en else '/es/')] + [(c, city_href(c)) for c in CITIES]
    li = ''.join(f'<li><a href="{h}">{c}</a></li>' if h else f'<li>{c}</li>' for c, h in cities)
    body = (
        '<div class="article">'
        + crumbs(lang, 'Areas We Serve' if en else 'Ubicaciones')
        + hero('Areas We Serve' if en else 'Ubicaciones',
               'Serving McAllen, Houston and the Rio Grande Valley' if en else 'Al servicio de McAllen, Houston y el Valle del Río Grande', e(intro))
        + '<div class="loc-grid">'
        + f'<div class="loc-card loc-card--main"><p class="loc-card__name">{mca}</p>'
          f'<iframe class="loc-card__map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{MAP_EMBED_MCALLEN}&amp;hl={lang}" '
          f'title="{"Map of the Carreras Law Firm office in McAllen, Texas" if en else "Mapa de la oficina de Carreras Law Firm en McAllen, Texas"}"></iframe>'
          '<p class="loc-card__addr">1200 Auburn Ave Ste. 490<br/>McAllen, TX 78504</p>'
          f'<a class="loc-card__tel" href="{TEL}">{PHONE}</a>'
          f'<a class="btn btn--primary" href="{MAPS_MCALLEN}" rel="noopener" target="_blank">{dirs}</a></div>'
        + f'<div class="loc-card"><p class="loc-card__name"><a href="{"/houston-personal-injury-lawyer/" if en else "/es/abogado-de-lesiones-personales-en-houston/"}">{hou}</a></p>'
          f'<iframe class="loc-card__map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{MAP_EMBED_HOUSTON}&amp;hl={lang}" '
          f'title="{"Map of the Carreras Law Firm office in Houston, Texas" if en else "Mapa de la oficina de Carreras Law Firm en Houston, Texas"}"></iframe>'
          '<p class="loc-card__addr">440 Louisiana St., Suite 972<br/>Houston, TX 77002</p>'
          f'<a class="loc-card__tel" href="{TEL}">{PHONE}</a>'
          f'<a class="btn btn--secondary" href="{MAPS_HOUSTON}" rel="noopener" target="_blank">{dirs}</a></div>'
        + '</div>'
        + '<p class="city-lbl">' + ('We Serve All Communities Across the Rio Grande Valley' if en else
                                    'Atendemos a todas las comunidades del Valle del Río Grande') + '</p>'
        + f'<ul class="city-grid">{li}</ul>'
        + '<p class="city-lbl">' + ('We Serve All of Texas' if en else 'Atendemos todo Texas') + '</p>'
        + '<div class="tx-office"><div><p class="tx-office__eyebrow">' + ('Houston Office' if en else 'Oficina en Houston') + '</p>'
          f'<p class="tx-office__city"><a href="{"/houston-personal-injury-lawyer/" if en else "/es/abogado-de-lesiones-personales-en-houston/"}">'
          + ('Houston Personal Injury Lawyer' if en else 'Abogado de lesiones personales en Houston') + '</a></p>'
          '<p class="tx-office__addr">440 Louisiana St., Suite 972<br/>Houston, TX 77002</p></div>'
          f'<div class="tx-office__act"><a class="tx-office__tel" href="{TEL}">{PHONE}</a>'
          f'<a class="btn btn--primary" href="{MAPS_HOUSTON}" rel="noopener" target="_blank">{dirs}</a></div></div>'
        + cta(lang) + '</div>\n')
    return head(lang, *t, '/areas-we-serve/', '/es/ubicaciones/') + body + FOOT


# ── 4 · Resources / Recursos ──────────────────────────────────────────────────
G = '/resources/legal-guides/'
GUIDES_PI = [  # (EN file, ES file) — titles are read from each guide's H1
    ('how-much-is-my-car-accident-case-worth-texas.html', 'cuanto-vale-mi-caso-de-choque-texas.html'),
    ('how-long-to-file-car-accident-claim-texas.html', 'cuanto-tiempo-tengo-para-reclamar-choque-texas.html'),
    ('texas-51-percent-rule.html', 'regla-51-texas.html'),
    ('who-pays-medical-bills-after-car-accident-texas.html', 'quien-paga-mis-cuentas-medicas-accidente-texas.html'),
    ('uninsured-motorist-accident-lawyer-texas.html', 'que-pasa-si-el-otro-conductor-no-tiene-seguro-texas.html'),
    ('injury-claim-texas-without-papers.html', 'reclamo-de-lesiones-sin-papeles-texas.html'),
]
GUIDES_ACC = [
    ('what-to-do-after-a-car-accident-texas.html', 'que-hacer-despues-de-un-choque-en-texas.html'),
    ('what-to-do-after-truck-accident-texas.html', 'primeros-pasos-accidente-camion-texas.html'),
    ('what-not-to-say-insurance-adjuster-texas.html', 'declaracion-grabada-al-seguro-texas.html'),
]
GOV = [  # same national and state agencies Trujillo lists
    ('https://www.nhtsa.gov/', 'National Highway Traffic Safety Administration', 'Administración Nacional de Seguridad del Tráfico en las Carreteras (NHTSA)'),
    ('https://www.transportation.gov/', 'U.S. Department of Transportation', 'Departamento de Transporte de EE. UU.'),
    ('https://www.nsc.org/', 'National Safety Council', 'Consejo Nacional de Seguridad (NSC)'),
    ('https://www.txdot.gov/', 'Texas Department of Transportation', 'Departamento de Transporte de Texas (TxDOT)'),
    ('https://cris.dot.state.tx.us/', 'Texas Crash Report Online Purchase System', 'Sistema de TxDOT para comprar reportes de choque (CRIS)'),
    ('https://www.tdi.texas.gov/', 'Texas Department of Insurance', 'Departamento de Seguros de Texas'),
]
CITY = [  # checked on the official sites on 2026-12-08
    ('https://www.mcallen.net/', 'City of McAllen', 'Ciudad de McAllen'),
    ('https://www.mcallen.net/departments/pd', 'McAllen Police Department', 'Departamento de Policía de McAllen'),
    ('https://www.exploremcallen.com/', 'Explore McAllen', 'Explore McAllen'),
    ('https://www.mcallen.net/metro', 'Metro McAllen (public transit)', 'Metro McAllen (transporte público)'),
    ('https://en.wikipedia.org/wiki/McAllen,_Texas', 'McAllen Wikipedia Page', 'McAllen en Wikipedia'),
]
COURTS = [
    ('https://www.hidalgocounty.us/', 'Hidalgo County Courthouse', 'Corte del Condado de Hidalgo', '100 N. Closner Blvd., Edinburg, TX 78539'),
    ('https://www.mcallen.net/departments/court', 'McAllen Municipal Court', 'Corte Municipal de McAllen', '1601 N. Bicentennial Blvd., McAllen, TX 78501'),
    ('https://www.txs.uscourts.gov/offices/mcallen', 'United States Courthouse (McAllen Division)', 'Corte Federal de EE. UU. (División McAllen)', '1701 W. Business Hwy 83, McAllen, TX 78501'),
]
LIBRARIES = [
    ('https://www.mcallenlibrary.net/locations', 'McAllen Public Library, Main Library', 'Biblioteca Pública de McAllen, biblioteca principal', '4001 N. 23rd St., McAllen, TX 78504'),
    ('https://www.mcallenlibrary.net/locations', 'Lark Branch Library', 'Biblioteca Sucursal Lark', '2601 Lark Ave., McAllen, TX 78504'),
    ('https://www.mcallenlibrary.net/locations', 'Palm View Branch Library', 'Biblioteca Sucursal Palm View', '3401 Jordan Rd. W., McAllen, TX 78503'),
]


def guide_url(f):
    # English guides live at /resources/[tema]/ (block 6), Spanish ones at /es/recursos/[tema]/ (block 7)
    for d in ('resources', 'es/recursos'):
        if os.path.exists(os.path.join(ROOT, d, f[:-5], 'index.html')):
            return f'/{d}/{f[:-5]}/'
    return G + f


def guide_title(f):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', read(guide_url(f).strip('/') + ('/index.html' if guide_url(f).endswith('/') else '')), re.S)
    return html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip()


def ext_list(rows, lang, addr=False):
    out = []
    for r in rows:
        name = r[1] if lang == 'en' else r[2]
        sub = f'<small>{e(r[3])}</small>' if addr else ''
        out.append(f'<li><a href="{r[0]}" rel="noopener" target="_blank">{e(name)}</a>{sub}</li>')
    return '<ul class="res-list">' + ''.join(out) + '</ul>'


def page_resources(lang):
    en = lang == 'en'
    t = (('Texas Personal Injury Resources - Carreras Law Firm',
          'Legal guides for injury victims in Texas, plus government agencies, courts and libraries in McAllen and the Rio Grande Valley. Free consultation: (346) 680-2695.')
         if en else
         ('Recursos de lesiones personales en Texas - Carreras Law Firm',
          'Guías legales para víctimas de accidentes en Texas, más agencias de gobierno, cortes y bibliotecas en McAllen y el Valle. Consulta gratis: (346) 680-2695.'))
    k = 0 if en else 1
    gl = lambda rows: '<ul class="res-list">' + ''.join(
        f'<li><a href="{guide_url(r[k])}">{e(guide_title(r[k]))}</a></li>' for r in rows) + '</ul>'
    s = (('personal-injury-resources', 'Personal Injury Resources', 'Recursos de lesiones personales'),
         ('additional-accident-information', 'Additional Accident Information', 'Información adicional sobre accidentes'),
         ('government-resources', 'Government Resources', 'Recursos del gobierno'),
         ('mcallen-tx-resources', 'McAllen, TX Resources', 'Recursos de McAllen, TX'),
         ('mcallen-tx-local-resources', 'McAllen, TX Local Resources', 'Recursos locales de McAllen, TX'))
    h2 = lambda i: f'<section class="idx-sec" id="{s[i][0]}"><h2>{e(s[i][1] if en else s[i][2])}</h2>'
    toc = '<ul class="idx-toc">' + ''.join(f'<li><a href="#{a}">{e(b if en else c)}</a></li>' for a, b, c in s) + '</ul>'
    intro = ('Understanding your options is an important first step after an accident. Here you will find our legal guides, plus government agencies and local services in McAllen for injury victims and their families.'
             if en else
             'Entender tus opciones es un primer paso importante después de un accidente. Aquí encuentras nuestras guías legales, más agencias de gobierno y servicios locales en McAllen para víctimas de accidentes y sus familias.')
    intro2 = (f'If you were hurt in a car crash, a truck accident, a fall or another accident caused by someone else, call Carreras Law Firm at <a href="{TEL}" style="color:var(--klein)">{PHONE}</a> for a free consultation.'
              if en else
              f'Si te lastimaste en un choque, un accidente de camión, una caída u otro accidente por culpa de alguien más, llama a Carreras Law Firm al <a href="{TEL}" style="color:var(--klein)">{PHONE}</a> para una consulta gratis.')
    body = (
        '<div class="article">'
        + crumbs(lang, 'Resources' if en else 'Recursos')
        + hero('Texas Personal Injury Resources' if en else 'Recursos de lesiones personales en Texas',
               'Legal guides, in plain language' if en else 'Guías legales, en español o inglés y sin letra chiquita', e(intro))
        + f'<p style="font-size:17px;color:var(--ink-60);max-width:62ch;line-height:1.5;margin:18px 0 0">{intro2}</p>'
        + toc
        + h2(0) + gl(GUIDES_PI) + '</section>'
        + h2(1) + gl(GUIDES_ACC) + '</section>'
        + h2(2) + ext_list(GOV, lang) + '</section>'
        + h2(3) + ext_list(CITY, lang) + '</section>'
        + h2(4)
        + '<h3>' + ('Hidalgo County Courts' if en else 'Cortes del Condado de Hidalgo') + '</h3>' + ext_list(COURTS, lang, True)
        + '<h3>' + ('McAllen Public Library' if en else 'Biblioteca Pública de McAllen') + '</h3>' + ext_list(LIBRARIES, lang, True)
        + '<p class="idx-note">' + ('*Disclaimer: we do not endorse these organizations or profit from having them listed on our website.' if en else
                                    '*Aviso: no respaldamos a estas organizaciones ni ganamos nada por incluirlas en nuestro sitio.') + '</p>'
        + '</section>'
                + cta(lang) + '</div>\n')
    return head(lang, *t, '/resources/', '/es/recursos/') + body + FOOT


# ── 5 · Contact / Contacto (home intake form copied as is) ────────────────────
def page_contact(lang):
    en = lang == 'en'
    src = HOME[lang]
    style = between(src, '<style>', '</style>')
    css = (style + '\n<style>\n  h1.hero__eyebrow{margin:0;font-family:var(--body);line-height:1.4}\n'
           '  .contact-sec{padding:96px var(--gutter) 0}\n'
           '  .contact-sec .section__title{max-width:20ch}\n'
           '  .contact-sec > p{font-size:17px;color:var(--ink-60);max-width:62ch;line-height:1.5;margin:18px 0 0}\n'
           '  .contact-sec .channels{padding:0;margin-top:40px}\n'
           '  .c-offices{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:40px}\n'
           '  .c-office{border:1px solid var(--ink-10);border-radius:var(--r-lg);padding:24px;background:#fff;display:flex;flex-direction:column;gap:8px}\n'
           '  .c-office__name{font-family:var(--display);font-weight:600;font-size:20px;letter-spacing:-0.02em;color:var(--klein);margin:0}\n'
           '  .c-office p{margin:0;font-size:15px;line-height:1.45}\n'
           '  .c-office a{font-weight:600}\n'
           '  .c-office .c-office__dir{color:var(--klein);font-weight:500;font-size:14px}\n'
           '  @media(max-width:768px){.contact-sec{padding:64px var(--gutter) 0}.c-offices{grid-template-columns:1fr}}\n</style>')
    t = (('Contact Our McAllen Personal Injury Attorneys - Carreras Law Firm',
          'Contact Carreras Law Firm in McAllen, TX: free consultation by phone, text, WhatsApp or our form. Offices in McAllen and Houston. (346) 680-2695.')
         if en else
         ('Contacta a nuestros abogados de lesiones personales en McAllen - Carreras Law Firm',
          'Contacta a Carreras Law Firm en McAllen, TX: consulta gratis por teléfono, mensaje, WhatsApp o nuestro formulario. Oficinas en McAllen y Houston. (346) 680-2695.'))
    h1 = 'Contact Our McAllen Injury Attorneys Today' if en else 'Habla hoy con nuestros abogados de lesiones en McAllen'
    hero_sec = between(src, '<section class="hero" id="intake">', '</section>')
    hero_sec = re.sub(r'<span class="hero__eyebrow">.*?</span>', f'<h1 class="hero__eyebrow">{e(h1)}</h1>', hero_sec, count=1, flags=re.S)
    channels = between(src, '<div class="channels" id="contact"', '</div>\n<p style="text-align:center', include_end=False) + '</div>'
    channels = channels.replace(' id="contact" style="margin-top:80px"', '')
    if not en:  # the Spanish home channels still carry the English prefilled text; use the Spanish one here
        channels = channels.replace('Hi%2C%20I%20found%20you%20on%20your%20website.%20I%20need%20help%20with%20a%20case.',
                                    'Hola%2C%20los%20encontr%C3%A9%20en%20su%20p%C3%A1gina%20de%20internet.%20Necesito%20ayuda%20con%20un%20caso.')
    channels_note = re.search(r'<p style="text-align:center;[^"]*">(.*?)</p>', src, re.S).group(1)
    script = between(src, '<script>\n    // ─── Language toggle ───', '</script>')
    # the sticky bar of the home page is not on this page
    script = re.sub(r"\n    // ─── Sticky CTA on scroll ───.*?\}\);\n", '\n', script, count=1, flags=re.S)
    # task K: the leads of this page arrive in Formspree marked as the contact form
    script = script.replace("form: 'home'", "form: 'contact'")
    dirs = 'Get Directions →' if en else 'Cómo llegar →'
    offices = (
        '<div class="c-offices">'
        f'<div class="c-office"><p class="c-office__name">{"McAllen Injury Lawyers" if en else "Abogados de lesiones personales en McAllen"}</p>'
        '<p>1200 Auburn Ave Ste. 490<br/>McAllen, TX 78504</p>'
        f'<a href="{TEL}">{PHONE}</a><a class="c-office__dir" href="{MAPS_MCALLEN}" rel="noopener" target="_blank">{dirs}</a></div>'
        f'<div class="c-office"><p class="c-office__name">{"Houston Injury Lawyers" if en else "Abogados de lesiones personales en Houston"}</p>'
        '<p>440 Louisiana St., Suite 972<br/>Houston, TX 77002</p>'
        f'<a href="{TEL}">{PHONE}</a><a class="c-office__dir" href="{MAPS_HOUSTON}" rel="noopener" target="_blank">{dirs}</a></div>'
        '</div>')
    body = (
        hero_sec + '\n'
        + '<section class="contact-sec">'
        + '<h2 class="section__title">' + ('An Experienced Injury Lawyer Is Ready to Help' if en else
                                           'Un abogado de lesiones con experiencia está listo para ayudarte') + '</h2>'
        + f'<p>{channels_note.strip()}</p>'
        + channels + '\n' + offices
        + '</section>\n'
        + script + '\n')
    return head(lang, *t, '/contact-us/', '/es/contacto/', extra_css=css) + body + FOOT


PAGES = [
    ('mcallen-practice-areas/index.html', page_mcallen, 'en'),
    ('es/areas-de-practica-en-mcallen/index.html', page_mcallen, 'es'),
    ('rio-grande-valley-practice-areas/index.html', page_valley, 'en'),
    ('es/areas-de-practica-en-el-valle/index.html', page_valley, 'es'),
    ('areas-we-serve/index.html', page_areas, 'en'),
    ('es/ubicaciones/index.html', page_areas, 'es'),
    ('resources/index.html', page_resources, 'en'),
    ('es/recursos/index.html', page_resources, 'es'),
    ('contact-us/index.html', page_contact, 'en'),
    ('es/contacto/index.html', page_contact, 'es'),
]


def main():
    for rel, fn, lang in PAGES:
        out = fn(lang)
        path = os.path.join(ROOT, rel)
        if os.path.exists(path):  # keep the header/footer build-chrome.py already wrote
            old = read(rel)
            for a, b in (('<!-- site-header:start', '<!-- site-header:end -->'), ('<!-- site-footer:start', '<!-- site-footer:end -->')):
                if a in old:
                    out = re.sub(re.escape(a) + r'.*?' + re.escape(b), lambda m: between(old, a, b), out, count=1, flags=re.S)
        write(rel, out)
        print('wrote', rel)


if __name__ == '__main__':
    main()
