#!/usr/bin/env python3
"""Builds the content pages added after the move (blocks A to G of the 10 Dec 2026 handoff).

    python3 scripts/build-pages.py && python3 scripts/build-chrome.py

Each page is written whole from the data below; build-chrome.py then fills the header, the 24/7 bar
and the footer. Head, base styles and the blue closing band are the same ones the index pages use
(scripts/build-indices.py), so these pages look like the rest of the site.

Facts come only from the handoff's business data and the Markin bio master v3. Nothing else is claimed.
"""
import html
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location('build_indices', os.path.join(ROOT, 'scripts', 'build-indices.py'))
bi = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bi)

SITE = bi.SITE
TEL, PHONE = bi.TEL, bi.PHONE
WA = 'https://wa.me/19563286064'
e = bi.e

# Extra styles for these pages (bio pages, sidebars, city pages); appended to the index-page styles.
PAGE_CSS = '''<style>
    .bio-hero { display: grid; grid-template-columns: minmax(0, 340px) minmax(0, 1fr); gap: 48px; align-items: center; margin: 8px 0 56px; }
    .bio-hero__photo { border-radius: 20px; overflow: hidden; aspect-ratio: 4/5; background: #0f0f0f; }
    .bio-hero__photo img { width: 100%; height: 100%; object-fit: cover; filter: grayscale(1); display: block; }
    .bio-hero .idx-h1 { margin: 0 0 8px; }
    .bio-facts { list-style: none; padding: 0; margin: 24px 0 0; display: grid; gap: 10px; }
    .bio-facts li { padding-left: 18px; position: relative; font-size: 15px; line-height: 1.5; }
    .bio-facts li::before { content: ""; position: absolute; left: 0; top: 9px; width: 7px; height: 7px; border-radius: 99px; background: var(--klein, #002FA7); }
    .bio-sec { max-width: 760px; margin: 0 0 40px; }
    .bio-sec h2 { margin: 0 0 14px; }
    .bio-sec p { margin: 0 0 14px; font-size: 17px; line-height: 1.65; }
    .bio-links { display: flex; flex-wrap: wrap; gap: 12px; margin: 8px 0 48px; }
    @media (max-width: 760px) { .bio-hero { grid-template-columns: 1fr; gap: 24px; } .bio-hero__photo { max-width: 320px; } }
</style>'''


def head(lang, title, desc, url_en, url_es, schema=None):
    assert len(title) <= 60, (title, len(title))
    assert 140 <= len(desc) <= 155, (desc, len(desc))
    h = bi.head(lang, title, desc, url_en, url_es, bi.BASE_CSS + '\n' + bi.EXTRA_CSS + '\n' + PAGE_CSS)
    if schema:
        h = h.replace('</head>', '<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False) + '</script>\n</head>', 1)
    return h


def crumbs(lang, trail):
    """trail: [(label, href or None), ...] after Home."""
    home = ('/', 'Home') if lang == 'en' else ('/es/', 'Inicio')
    out = f'<nav aria-label="breadcrumb" class="breadcrumb"><a href="{home[0]}">{home[1]}</a>'
    for label, href in trail:
        out += '<span class="sep">/</span>' + (f'<a href="{href}">{e(label)}</a>' if href else f'<span style="color:var(--ink-60)">{e(label)}</span>')
    return out + '</nav>'


def breadcrumb_schema(lang, trail):
    home = ('/', 'Home') if lang == 'en' else ('/es/', 'Inicio')
    items = [(home[1], home[0])] + trail
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + h} for i, (n, h) in enumerate(items)]}


def write(rel, s):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path):  # keep the header/footer build-chrome.py already wrote
        old = open(path, encoding='utf-8').read()
        for a, b in (('<!-- site-header:start', '<!-- site-header:end -->'), ('<!-- site-footer:start', '<!-- site-footer:end -->')):
            if a in old and a in s:
                s = re.sub(re.escape(a) + r'.*?' + re.escape(b), lambda m: bi.between(old, a, b), s, count=1, flags=re.S)
    open(path, 'w', encoding='utf-8').write(s)


# ── Block A · Markin Carreras (English page; the Spanish twin is the videos page, moved as is) ──
MARKIN_EN_URL, MARKIN_ES_URL = '/about/markin-carreras/', '/es/sobre-nosotros/markin-carreras/'
MARKIN_PERSON = {
    '@context': 'https://schema.org', '@type': 'Person', '@id': SITE + '/#markin', 'name': 'Markin Carreras',
    'jobTitle': 'Founder & Attorney', 'url': SITE + MARKIN_EN_URL,
    'image': SITE + '/assets/photography/markin-portrait-05.jpg',
    'worksFor': {'@type': 'LegalService', 'name': 'Carreras Law Firm PLLC', 'url': SITE + '/'},
    'birthPlace': {'@type': 'Place', 'name': 'McAllen, Texas'},
    'alumniOf': [{'@type': 'CollegeOrUniversity', 'name': 'University of Houston Law Center'},
                 {'@type': 'CollegeOrUniversity', 'name': 'The University of Texas at San Antonio'}],
    'knowsLanguage': ['en', 'es'],
    'memberOf': [{'@type': 'Organization', 'name': n} for n in (
        'Texas Trial Lawyers Association', 'Houston Trial Lawyers Association',
        'Mexican American Bar Association of Houston', 'Houston Young Lawyers Association')],
    'award': 'Best Lawyers: Ones to Watch in America, 2027 edition, Personal Injury Litigation – Plaintiffs',
}


def page_markin_en():
    trail = [('About Us', '/about/'), ('Markin Carreras', MARKIN_EN_URL)]
    facts = ['State Bar of Texas No. 24121268, licensed November 6, 2020',
             'J.D., University of Houston Law Center (2020)',
             'B.S. in Criminal Justice, The University of Texas at San Antonio',
             'Best Lawyers: Ones to Watch® in America, 2027 edition',
             'Member of TTLA, HTLA, MABA Houston and HYLA',
             'English and Spanish, without an interpreter']
    secs = [
        ('From the Rio Grande Valley', [
            'Markin was born in McAllen and grew up crossing the border every day between Reynosa and McAllen.']),
        ('A Career on the Side of Injured People', [
            'Licensed by the State Bar of Texas since 2020, Markin has spent his entire career on the plaintiff side of personal injury litigation. '
            'Before founding his own firm in 2026, he litigated injury cases in Harris and Montgomery County courts as an associate at The James Law Firm '
            'and as an attorney at The Soliz Law Firm in Houston. He has represented injured children in more than 30 minor-settlement hearings in '
            'Harris County district courts and authored a guardian ad litem practice guide now used by other Texas attorneys.']),
        ('How Markin Works', [
            'Markin is fully bilingual and handles client meetings and hearings in Spanish without an interpreter. He built Carreras Law Firm on a simple '
            'idea: injured people deserve direct access to a real attorney, not a call center. Every week he publishes short, plain-language videos '
            'explaining how insurance companies handle injury claims in Texas, so families know what to say, and what not to say, after a crash.']),
        ('Recognition and Memberships', [
            'Markin was recognized for the first time in the 2027 edition of Best Lawyers: Ones to Watch® in America for Personal Injury Litigation – '
            'Plaintiffs. He is a member of the Texas Trial Lawyers Association, the Houston Trial Lawyers Association, the Mexican American Bar '
            'Association of Houston, and the Houston Young Lawyers Association, and he takes on pro bono probate matters for families who could not '
            'otherwise afford counsel.']),
        ('Education', [
            'He earned his J.D. from the University of Houston Law Center and his B.S. in Criminal Justice from The University of Texas at San Antonio.']),
    ]
    intro = ('Markin Carreras is a Texas personal injury attorney and the founder of Carreras Law Firm PLLC, with offices in McAllen and Houston. '
             'He represents people injured in car and 18-wheeler crashes, pedestrian and hit-and-run collisions, unsafe-property incidents, and '
             'wrongful death cases across the Rio Grande Valley and Harris County, including claims involving government entities.')
    body = ('<div class="article">' + crumbs('en', [('About Us', '/about/'), ('Markin Carreras', None)])
            + '<section class="bio-hero"><div class="bio-hero__photo"><img alt="Markin Carreras, personal injury attorney in McAllen, Texas" '
              'src="/assets/photography/markin-portrait-05.jpg" width="680" height="850"/></div><div>'
              '<h1 class="idx-h1">Markin Carreras</h1>'
              '<p class="ghero__title">McAllen Personal Injury Attorney · Founder of Carreras Law Firm</p>'
              f'<p>{e(intro)}</p>'
              '<ul class="bio-facts">' + ''.join(f'<li>{e(f)}</li>' for f in facts) + '</ul></div></section>'
            + ''.join(f'<section class="bio-sec"><h2>{e(h)}</h2>' + ''.join(f'<p>{e(p)}</p>' for p in ps) + '</section>' for h, ps in secs)
            + '<div class="bio-links">'
              f'<a class="btn btn--primary" href="{MARKIN_ES_URL}" hreflang="es">Watch Markin\'s videos (in Spanish) →</a>'
              '<a class="btn btn--secondary" href="/about/">About Carreras Law Firm →</a></div>'
            + bi.cta('en') + '</div>\n')
    title = 'Markin Carreras | McAllen Personal Injury Attorney'
    desc = ('Markin Carreras, founder of Carreras Law Firm, is a bilingual Texas personal injury attorney born in McAllen. '
            'Licensed since 2020. Free consultation.')
    schema = [MARKIN_PERSON, breadcrumb_schema('en', trail)]
    return head('en', title, desc, MARKIN_EN_URL, MARKIN_ES_URL, schema) + body + bi.FOOT


# ── Blocks D and E · City pages ("[City] Personal Injury Lawyer") and city indexes ─────────────────────
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'data'))
import city_content as CC  # noqa: E402

_sspec = importlib.util.spec_from_file_location('build_sidebar', os.path.join(ROOT, 'scripts', 'build-sidebar.py'))
sb = importlib.util.module_from_spec(_sspec)
_sspec.loader.exec_module(sb)

CITY_CSS = '''<style>
    .cp-hero { display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr); gap: 40px; align-items: start; margin: 8px 0 40px; }
    .cp-hero .idx-h1 { margin: 0 0 16px; }
    .cp-lead { font-size: 18px; line-height: 1.6; color: var(--ink-60, rgba(15,15,15,.6)); margin: 0 0 24px; }
    .cp-actions { display: flex; flex-wrap: wrap; gap: 12px; margin: 0 0 18px; }
    .cp-trust { display: flex; flex-wrap: wrap; align-items: center; gap: 14px; font-size: 13px; color: var(--ink-60, rgba(15,15,15,.6)); }
    .g-badge { display: inline-flex; align-items: center; gap: 6px; padding: 6px 10px; border: 1px solid rgba(15,15,15,.08); border-radius: 999px; background: #FEF9F6; font-size: 13px; font-weight: 600; color: #0F0F0F; white-space: nowrap; text-decoration: none; }
    .g-badge__g { width: 16px; height: 16px; } .g-badge__stars { color: #F5A623; letter-spacing: 1px; }
    .cp-form-card { background: #fff; border: 1px solid rgba(15,15,15,.08); border-radius: 20px; padding: 26px; box-shadow: 0 12px 32px rgba(15,15,15,.06); }
    .cp-form-card__title { font-family: var(--display); font-weight: 600; font-size: 20px; letter-spacing: -0.02em; margin: 0 0 4px; }
    .cp-form-card__sub { font-size: 14px; color: rgba(15,15,15,.6); margin: 0 0 18px; }
    .cp-form label { display: block; font-size: 13px; font-weight: 600; margin: 0 0 6px; }
    .cp-form input, .cp-form textarea { width: 100%; box-sizing: border-box; font: inherit; font-size: 15px; padding: 12px 14px; border: 1px solid rgba(15,15,15,.16); border-radius: 12px; background: #FEF9F6; margin: 0 0 14px; }
    .cp-form input[aria-invalid="true"] { border-color: #7A1F0F; }
    .cp-form textarea { min-height: 84px; resize: vertical; }
    .cp-form button { width: 100%; justify-content: center; }
    .cp-contact { display: grid; gap: 12px; } .cp-contact .btn { width: 100%; justify-content: center; box-sizing: border-box; }
    .cp-form-card { position: relative; } .cp-form__error { font-size: 14px; line-height: 1.45; color: #7A1F0F; margin: 0 0 10px; } .cp-form__error a { color: inherit; }
    .cp-form__or { font-size: 12px; letter-spacing: .06em; text-transform: uppercase; color: rgba(15,15,15,.6); text-align: center; margin: 18px 0 10px; font-weight: 600; }
    .cp-form__fine { font-size: 12px; color: rgba(15,15,15,.6); margin: 10px 0 0; text-align: center; }
    .cp-form__thanks { text-align: center; padding: 18px 0; } .cp-form__thanks strong { display: block; font-size: 20px; margin: 0 0 6px; }
    .cp-toc { background: var(--cream-2, #F4EFEB); border-radius: 16px; padding: 22px 26px; margin: 0 0 48px; }
    .cp-toc__lbl { font-size: 11px; letter-spacing: .08em; text-transform: uppercase; color: var(--klein, #002FA7); margin: 0 0 10px; font-weight: 600; }
    .cp-toc ol { margin: 0; padding-left: 20px; display: grid; gap: 6px; font-size: 15px; } .cp-toc a { color: inherit; text-decoration: none; } .cp-toc a:hover { color: var(--klein, #002FA7); }
    .cp-sec { max-width: 760px; margin: 0 0 44px; scroll-margin-top: 96px; }
    .cp-sec h2 { margin: 0 0 14px; } .cp-sec h3 { font-size: 19px; margin: 22px 0 8px; }
    .cp-sec p, .cp-sec li { font-size: 17px; line-height: 1.65; } .cp-sec p { margin: 0 0 14px; }
    .cp-sec a:not(.btn) { color: var(--klein, #002FA7); }
    .cp-list, .cp-steps { margin: 0 0 16px; padding-left: 22px; display: grid; gap: 8px; }
    .cp-links { columns: 2; column-gap: 32px; list-style: none; padding: 0; margin: 0 0 16px; } .cp-links li { break-inside: avoid; padding: 6px 0; border-bottom: 1px solid rgba(15,15,15,.08); }
    .cp-map { width: 100%; height: 320px; border: 0; border-radius: 16px; margin: 8px 0 16px; }
    .cp-twin { font-size: 14px; margin: 0 0 40px; }
    @media (max-width: 900px) { .cp-hero { grid-template-columns: 1fr; } .cp-links { columns: 1; } }
</style>'''

GBADGE = ('<a aria-label="{label}" class="g-badge" href="https://share.google/4TuXz5RA0FwBC743K" rel="noreferrer" target="_blank">'
          '<svg aria-hidden="true" class="g-badge__g" viewBox="0 0 48 48"><path d="M43.6 20.1H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 8 3l5.7-5.7C34 6.1 29.3 4 24 4 13 4 4 13 4 24s9 20 20 20 20-9 20-20c0-1.3-.1-2.6-.4-3.9z" fill="#FFC107"></path><path d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 8 3l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z" fill="#FF3D00"></path><path d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-7.9l-6.5 5C9.5 39.6 16.2 44 24 44z" fill="#4CAF50"></path><path d="M43.6 20.1H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.6-.4-3.9z" fill="#1976D2"></path></svg>'
          '<span aria-hidden="true" class="g-badge__stars">★★★★★</span><span aria-hidden="true">{text}</span></a>')

OFFICES = {
    'mcallen': {'name': 'Carreras Law Firm PLLC · McAllen', 'street': '1200 Auburn Ave Ste. 490', 'city': 'McAllen', 'zip': '78504',
                'embed': bi.MAP_EMBED_MCALLEN, 'dir': bi.MAPS_MCALLEN},
    'houston': {'name': 'Carreras Law Firm PLLC · Houston', 'street': '440 Louisiana St., Suite 972', 'city': 'Houston', 'zip': '77002',
                'embed': bi.MAP_EMBED_HOUSTON, 'dir': bi.MAPS_HOUSTON},
}
HOUSTON_TYPES = {'en': ['Car accidents', 'Truck and 18-wheeler accidents', 'Motorcycle accidents', 'Pedestrian and hit-and-run accidents',
                        'Slip and fall and unsafe property', 'Brain and catastrophic injuries', 'Wrongful death'],
                 'es': ['Choques de auto', 'Accidentes de camión y tráiler', 'Accidentes de motocicleta', 'Atropellos y choques con fuga',
                        'Resbalones, caídas y propiedades inseguras', 'Lesiones cerebrales y catastróficas', 'Muerte por negligencia']}


def city_urls(slug):
    if slug == 'houston':
        return ('/houston-personal-injury-lawyer/', '/es/abogado-de-lesiones-personales-en-houston/'), None
    return sb.city_urls(slug)


def legal_services(area):
    out = []
    for k in ('mcallen', 'houston'):
        o = OFFICES[k]
        out.append({'@context': 'https://schema.org', '@type': 'LegalService', '@id': f'{SITE}/#office-{k}', 'name': o['name'],
                    'url': SITE + '/', 'telephone': '+1-346-680-2695',
                    'address': {'@type': 'PostalAddress', 'streetAddress': o['street'], 'addressLocality': o['city'],
                                'addressRegion': 'TX', 'postalCode': o['zip'], 'addressCountry': 'US'},
                    'areaServed': {'@type': 'City', 'name': area + ', Texas'}})
    return out


def faq_schema(qas):
    strip = lambda s: re.sub(r'<[^>]+>', '', s)
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip(a)}} for q, a in qas]}


# Task I put a contact block in place of the form while no form sent leads anywhere.
# Task K: the form sends to Formspree (FORMSPREE_ENDPOINT in /assets/js/consent.js) and the call / WhatsApp
# buttons stay under it. False brings back the contact block alone.
CITY_FORM_ENABLED = True


def contact_card(lang):
    en = lang == 'en'
    msg = sb.quote(sb.MSG[lang], safe='')
    return ('<div class="cp-form-card">'
            f'<p class="cp-form-card__title">{"Talk to us now" if en else "Habla con nosotros ahora"}</p>'
            f'<p class="cp-form-card__sub">{"24/7 · Free consultation" if en else "24/7 · Consulta gratis"}</p>'
            '<div class="cp-contact">'
            f'<a class="btn btn--primary" href="{TEL}">{"Call" if en else "Llama al"} {PHONE}</a>'
            f'<a class="btn btn--secondary wa-link" href="{WA}?text={msg}" rel="noreferrer" target="_blank">WhatsApp (956) 328-6064</a>'
            '</div>'
            f'<p class="cp-form__fine">{"English or Spanish. No fee unless we win." if en else "En español o en inglés. No cobramos si no ganamos."}</p>'
            '</div>')


def lead_card(lang):
    return intake_card(lang) if CITY_FORM_ENABLED else contact_card(lang)


def intake_card(lang):
    en = lang == 'en'
    return ('<div class="cp-form-card">'
            f'<p class="cp-form-card__title">{"Get your free case review" if en else "Pide tu revisión gratis"}</p>'
            f'<p class="cp-form-card__sub">{"Tell us how to reach you. A member of our team calls you back." if en else "Déjanos tus datos y alguien de nuestro equipo te llama."}</p>'
            '<form class="cp-form" novalidate>'
            f'<label for="cpName">{"Full name" if en else "Nombre completo"}</label><input id="cpName" name="name" autocomplete="name" required>'
            f'<label for="cpPhone">{"Phone" if en else "Teléfono"}</label><input id="cpPhone" name="phone" type="tel" autocomplete="tel" required>'
            f'<label for="cpWhat">{"What happened? (optional)" if en else "¿Qué pasó? (opcional)"}</label><textarea id="cpWhat" name="what"></textarea>'
            f'<button class="btn btn--primary" type="submit">{"Get My Free Consultation" if en else "Solicitar consulta gratis"}</button>'
            '<div aria-hidden="true" style="position:absolute;left:-9999px;top:-9999px;"><input name="_gotcha" tabindex="-1" autocomplete="off"></div>'
            '<p class="cp-form__error" role="alert" hidden></p>'
            f'<p class="cp-form__fine">{"Free and confidential. No fee unless we win." if en else "Gratis y confidencial. No cobramos si no ganamos."}</p>'
            '</form>'
            f'<div class="cp-form__thanks" hidden><strong></strong>{"We received your information. Our team will call you back as soon as possible. If it is urgent, call (346) 680-2695." if en else "Recibimos tus datos. Nuestro equipo te llama lo antes posible. Si es urgente, llama al (346) 680-2695."}</div>'
            f'<p class="cp-form__or">{"Or talk to us now · 24/7" if en else "O habla con nosotros ahora · 24/7"}</p>'
            '<div class="cp-contact">'
            f'<a class="btn btn--secondary" href="{TEL}">{"Call" if en else "Llama al"} {PHONE}</a>'
            f'<a class="btn btn--secondary wa-link" href="{WA}?text={sb.quote(sb.MSG[lang], safe="")}" rel="noreferrer" target="_blank">WhatsApp (956) 328-6064</a>'
            '</div>'
            '</div>')


def fit(variants):
    """First meta description that is 140 to 155 characters long."""
    for v in variants:
        if 140 <= len(v) <= 155:
            return v
    raise SystemExit('no description fits: ' + variants[0])


def page_city(slug, lang):
    en = lang == 'en'
    c = CC.CITIES[slug]
    d = c[lang]
    n = c['name'] if en else c['es_name']
    g = CC.GUIDES[lang]
    sh = CC.shared(lang, c, g)
    (url_en, url_es), idx = city_urls(slug)
    me = url_en if en else url_es
    h1 = f'{n} Personal Injury Lawyer' if en else f'Abogado de lesiones personales en {n}'
    h2 = [t.format(c=n) for t in CC.H2[lang]]
    ids = ['why', 'after', 'areas', 'worth', 'cost', 'time', 'fault', 'faq', 'contact']
    msg = sb.quote(sb.MSG[lang], safe='')
    # practice areas of the city
    if slug == 'houston':
        pa = (f'<p>{e(d["pa_intro"])}</p><ul class="cp-list">' + ''.join(f'<li>{e(t)}</li>' for t in HOUSTON_TYPES[lang]) + '</ul>'
              + (f'<p>Each type of case is explained on our <a href="/mcallen-practice-areas/">practice areas</a> pages.</p>' if en else
                 f'<p>Cada tipo de caso lo explicamos en nuestras <a href="/es/areas-de-practica-en-mcallen/">áreas de práctica</a>.</p>'))
    else:
        label = {s: (a, b) for s, a, b in sb.SERVICES}
        items = []
        for svc, u_en, u_es in sb.services_of(slug):
            href = u_en if en else u_es
            if href:
                t = f'{n} {label[svc][0]} Lawyer' if en else f'Abogado de {label[svc][1]} en {n}'
                items.append(f'<li><a href="{href}">{e(t)}</a></li>')
        pa = ((f'<p>These are the personal injury cases we handle in {n}. Each page explains how Texas law applies and what to do next.</p>' if en else
               f'<p>Estos son los casos de lesiones personales que llevamos en {n}. Cada página explica cómo aplica la ley de Texas y qué hacer después.</p>')
              + '<ul class="cp-links">' + ''.join(items) + '</ul>'
              + f'<p><a href="{idx[0] if en else idx[1]}">{"All " + n + " practice areas" if en else "Todas las áreas de práctica en " + n} →</a></p>')
    faq = d['faq'] + sh['faq']
    office = OFFICES[c['office']]
    o_lbl = (f'Our {office["city"]} office' if en else f'Nuestra oficina de {office["city"]}')
    secs = {
        'why': ''.join(sh['why']) + f'<p>{e(d["why_local"])}</p>',
        'after': f'<p>{e(d["after_local"])}</p>' + ''.join(sh['after_steps']),
        'areas': pa,
        'worth': ''.join(sh['worth']), 'cost': ''.join(sh['cost']), 'time': ''.join(sh['time']), 'fault': ''.join(sh['fault']),
        'faq': ''.join(f'<h3>{e(q)}</h3><p>{a}</p>' for q, a in faq),
        'contact': ''.join(sh['cta'])
            + f'<div class="cp-actions"><a class="btn btn--primary" href="{TEL}">{"Call" if en else "Llama al"} {PHONE}</a>'
              f'<a class="btn btn--secondary wa-link" href="{WA}?text={msg}" rel="noreferrer" target="_blank">{"Or message us on WhatsApp" if en else "O escríbenos por WhatsApp"}</a></div>'
            + f'<p><strong>{e(o_lbl)}:</strong> {e(office["street"])}, {e(office["city"])}, TX {office["zip"]} · '
              f'<a href="{office["dir"]}" rel="noopener" target="_blank">{"Get Directions" if en else "Cómo llegar"} →</a></p>'
            + f'<iframe class="cp-map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{office["embed"]}&amp;hl={lang}" '
              f'title="{e(("Map of the Carreras Law Firm office in " if en else "Mapa de la oficina de Carreras Law Firm en ") + office["city"] + ", Texas")}"></iframe>',
    }
    toc = ('<nav class="cp-toc" aria-label="' + ('On this page' if en else 'En esta página') + '"><p class="cp-toc__lbl">'
           + ('On this page' if en else 'En esta página') + '</p><ol>'
           + ''.join(f'<li><a href="#{i}">{e(t)}</a></li>' for i, t in zip(ids, h2)) + '</ol></nav>')
    twin = (f'<p class="cp-twin"><a href="{url_es}" hreflang="es">Lee esta página en español →</a></p>' if en else
            f'<p class="cp-twin"><a href="{url_en}" hreflang="en">Read this page in English →</a></p>')
    trail = [('Areas We Serve' if en else 'Ubicaciones', '/areas-we-serve/' if en else '/es/ubicaciones/'), (h1, me)]
    hero = ('<section class="cp-hero"><div>'
            f'<h1 class="idx-h1">{e(h1)}</h1><p class="cp-lead">{e(d["intro"])}</p>'
            f'<div class="cp-actions"><a class="btn btn--primary" href="{TEL}">{"Call" if en else "Llama al"} {PHONE}</a>'
            f'<a class="btn btn--secondary wa-link" href="{WA}?text={msg}" rel="noreferrer" target="_blank">WhatsApp (956) 328-6064</a></div>'
            '<div class="cp-trust">' + GBADGE.format(label=('Google rating: 5.0 out of 5 stars, 8 reviews' if en else 'Calificación en Google: 5.0 de 5 estrellas, 8 reseñas'),
                                                     text=('5.0 · 8 reviews' if en else '5.0 · 8 reseñas'))
            + f'<span>{"Free consultation · English or Spanish · No fee unless we win" if en else "Consulta gratis · Español o inglés · No cobramos si no ganamos"}</span></div>'
            '</div>' + lead_card(lang) + '</section>')
    body = ('<div class="article">' + crumbs(lang, [trail[0], (h1, None)]) + hero + toc
            + ''.join(f'<section class="cp-sec" id="{i}"><h2>{e(t)}</h2>{secs[i]}</section>' for i, t in zip(ids, h2))
            + twin + '</div>\n' + ('<script src="/assets/js/city-intake.js" defer></script>\n' if CITY_FORM_ENABLED else ''))
    if en:
        title = f'{n} Personal Injury Lawyer | Carreras Law Firm'
        desc = d.get('desc') or fit([
            f'Hurt in {n}, TX? Carreras Law Firm helps injury victims in English or Spanish. Free consultation, no fee unless we win. Call (346) 680-2695.',
            f'Hurt in {n}, Texas? Carreras Law Firm helps injury victims in English or Spanish. Free consultation, no fee unless we win. Call (346) 680-2695.',
            f'Hurt in {n}, TX? Our bilingual injury lawyers help in English or Spanish. Free consultation, no fee unless we win. Call (346) 680-2695.',
            f'Injured in {n}? Carreras Law Firm helps in English or Spanish. Free consultation and no fee unless we win. Call (346) 680-2695.'])
    else:
        title = f'Abogado de lesiones personales en {n} | Carreras'
        desc = d.get('desc') or fit([
            f'¿Te lastimaste en {n}, TX? Carreras Law Firm te ayuda en español. Consulta gratis y no cobramos si no ganamos. Llama al (346) 680-2695.',
            f'¿Te lastimaste en {n}, Texas? Carreras Law Firm te ayuda en español. Consulta gratis y no cobramos si no ganamos. Llama al (346) 680-2695.',
            f'¿Te lastimaste en {n}? Carreras Law Firm te ayuda en español. Consulta gratis y no cobramos si no ganamos. Llama al (346) 680-2695.'])
    schema = legal_services(n) + [breadcrumb_schema(lang, trail), faq_schema(faq)]
    h = head(lang, title, desc, url_en, url_es, schema).replace('</head>', CITY_CSS + '\n</head>', 1)
    return h + body + bi.FOOT


def page_city_index(slug, lang):
    """'[City] Practice Areas': the city's published services, one line of text each (texts of the Valley index)."""
    en = lang == 'en'
    c = CC.CITIES[slug]
    n = c['name'] if en else c['es_name']
    (pi_en, pi_es), (idx_en, idx_es) = city_urls(slug)
    me = idx_en if en else idx_es
    h1 = f'{n} Practice Areas' if en else f'Áreas de práctica en {n}'
    label = {s: (a, b) for s, a, b in sb.SERVICES}
    cards, items = [], []
    for svc, u_en, u_es in sb.services_of(slug):
        href = u_en if en else u_es
        if not href:
            continue
        t = f'{n} {label[svc][0]} Lawyer' if en else f'Abogado de {label[svc][1]} en {n}'
        text = bi.vtext(svc + '-lawyer.html', lang)
        cards.append(bi.card(t, text, href, more='Read more' if en else 'Ver más'))
        items.append((t, href))
    pi_t = f'{n} Personal Injury Lawyer' if en else f'Abogado de lesiones personales en {n}'
    intro = (f'Personal injury cases we handle in {n}, Texas. Each page explains how Texas law applies and what to do next. '
             'Free consultation in English or Spanish.' if en else
             f'Los casos de lesiones personales que llevamos en {n}, Texas. Cada página explica cómo aplica la ley de Texas y qué hacer después. '
             'Consulta gratis en español o inglés.')
    trail = [('Areas We Serve' if en else 'Ubicaciones', '/areas-we-serve/' if en else '/es/ubicaciones/'), (pi_t, pi_en if en else pi_es), (h1, me)]
    body = ('<div class="article">' + crumbs(lang, [(trail[0][0], trail[0][1]), (pi_t, trail[1][1]), (h1, None)])
            + bi.hero(h1, ('The cases we handle in ' + n) if en else ('Los casos que llevamos en ' + n), '')
            + '<section class="idx-sec"><h2>' + (f'We Handle Personal Injury Cases in {n}, Texas' if en else
                                                  f'Llevamos casos de lesiones personales en {n}, Texas') + '</h2>'
            + f'<p>{e(intro)}</p><div class="pa-grid">' + ''.join(cards) + '</div></section>'
            + '<section class="idx-sec"><h2>' + ('All Practice Areas' if en else 'Todas las áreas de práctica') + '</h2>'
            + bi.idx_list([(pi_t, pi_en if en else pi_es)] + items) + '</section>'
            + bi.cta(lang) + '</div>\n')
    if en:
        title = f'{n} Practice Areas | Carreras Law Firm'
        desc = fit([
            f'Personal injury cases Carreras Law Firm handles in {n}, TX: car, truck and motorcycle crashes and more. Free consultation. (346) 680-2695.',
            f'Personal injury cases Carreras Law Firm handles in {n}, Texas: car, truck and motorcycle crashes and more. Free consultation. (346) 680-2695.',
            f'Injury cases Carreras Law Firm handles in {n}, TX: car, truck and motorcycle crashes and more. Free consultation in English or Spanish. (346) 680-2695.'])
    else:
        title = f'Áreas de práctica en {n} | Carreras Law Firm'
        desc = fit([
            f'Casos de lesiones personales que lleva Carreras Law Firm en {n}, TX: choques de auto, camión, moto y más. Consulta gratis en español. (346) 680-2695.',
            f'Casos de lesiones que lleva Carreras Law Firm en {n}, TX: choques de auto, camión, moto y más. Consulta gratis en español. Llama al (346) 680-2695.',
            f'Casos de lesiones que lleva Carreras Law Firm en {n}, TX: choques de auto, camión, moto y más. Consulta gratis en español. (346) 680-2695.'])
    return head(lang, title, desc, idx_en, idx_es, [breadcrumb_schema(lang, trail)]) + body + bi.FOOT


# ── Block G · Meet the Team (not in the menu or the sitemap until the bios are approved) ─────────────
TEAM_CSS = '''<style>
    .team-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 24px; margin: 8px 0 56px; }
    .team-card { background: #fff; border: 1px solid rgba(15,15,15,.08); border-radius: 20px; overflow: hidden; display: flex; flex-direction: column; }
    .team-card img { width: 100%; aspect-ratio: 4 / 5; object-fit: cover; display: block; }
    .team-card__body { padding: 22px 24px 26px; display: flex; flex-direction: column; gap: 8px; }
    .team-card__name { font-family: var(--display); font-weight: 600; font-size: 22px; letter-spacing: -0.02em; margin: 0; }
    .team-card__name a { color: inherit; text-decoration: none; }
    .team-card__role { font-size: 13px; letter-spacing: .06em; text-transform: uppercase; color: var(--klein, #002FA7); margin: 0; }
    .team-card__bio { font-size: 15px; line-height: 1.6; margin: 0; color: rgba(15,15,15,.75); }
    .team-card__more { font-weight: 600; color: var(--klein, #002FA7); font-size: 15px; margin-top: 6px; }
</style>'''
TEAM_BIO = {
    'en': 'Markin Carreras is a bilingual Texas personal injury attorney, born in McAllen, and the founder of Carreras Law Firm, with offices in McAllen and Houston. '
          'Licensed since 2020, he represents people hurt in car and truck crashes, unsafe-property incidents, and wrongful death cases across the Rio Grande Valley. '
          'Best Lawyers: Ones to Watch® 2027.',
    'es': 'Markin Carreras es abogado de lesiones personales en Texas, bilingüe, nacido en McAllen y fundador de Carreras Law Firm, con oficinas en McAllen y Houston. '
          'Con licencia desde 2020, representa a personas lesionadas en choques de auto y tráiler, accidentes en propiedades inseguras y casos de muerte por negligencia en todo el Valle. '
          'Best Lawyers: Ones to Watch® 2027.',
}


def page_team(lang):
    en = lang == 'en'
    url_en, url_es = '/about/meet-the-team/', '/es/sobre-nosotros/equipo/'
    h1 = 'Meet the Team' if en else 'Conoce al equipo'
    trail = [('About Us' if en else 'Sobre Nosotros', '/about/' if en else '/es/sobre-nosotros/'), (h1, url_en if en else url_es)]
    mk = MARKIN_EN_URL if en else MARKIN_ES_URL
    more = 'Read Markin’s bio' if en else 'Lee la bio de Markin'
    card = ('<div class="team-grid"><article class="team-card">'
            f'<a href="{mk}"><img src="/assets/photography/markin-portrait-01.jpg" alt="Markin Carreras" loading="lazy"></a>'
            '<div class="team-card__body">'
            f'<h2 class="team-card__name"><a href="{mk}">Markin Carreras</a></h2>'
            f'<p class="team-card__role">{"Founder and Attorney" if en else "Fundador y abogado"}</p>'
            f'<p class="team-card__bio">{e(TEAM_BIO[lang])}</p>'
            f'<a class="team-card__more" href="{mk}">{more} →</a>'
            '</div></article></div>')
    intro = ('The people who answer your call and work on your case, in English or Spanish.' if en else
             'Las personas que contestan tu llamada y trabajan en tu caso, en español o en inglés.')
    body = ('<div class="article">' + crumbs(lang, [trail[0], (h1, None)])
            + bi.hero(h1, intro, '') + card + bi.cta(lang) + '</div>\n')
    if en:
        title, desc = ('Meet the Team | Carreras Law Firm',
                       'Meet the team at Carreras Law Firm, a bilingual personal injury firm in McAllen and Houston led by attorney Markin Carreras. Free consultation.')
    else:
        title, desc = ('Conoce al equipo | Carreras Law Firm',
                       'Conoce al equipo de Carreras Law Firm, despacho bilingüe de lesiones personales en McAllen y Houston, con el abogado Markin Carreras. Consulta gratis.')
    h = head(lang, title, desc, url_en, url_es, [breadcrumb_schema(lang, trail)]).replace('</head>', TEAM_CSS + '\n</head>', 1)
    return h + body + bi.FOOT


def city_pages(slugs, with_index=True):
    out = []
    for slug in slugs:
        (u_en, u_es), idx = city_urls(slug)
        out.append((u_en.strip('/') + '/index.html', lambda s=slug: page_city(s, 'en')))
        out.append((u_es.strip('/') + '/index.html', lambda s=slug: page_city(s, 'es')))
        if with_index and idx:
            out.append((idx[0].strip('/') + '/index.html', lambda s=slug: page_city_index(s, 'en')))
            out.append((idx[1].strip('/') + '/index.html', lambda s=slug: page_city_index(s, 'es')))
    return out


# Valley city pages of block E (Brownsville is the pilot)
E_CITIES = ['brownsville', 'edinburg', 'harlingen', 'pharr', 'mission', 'weslaco', 'san-juan', 'starbase']

PAGES = [
    ('about/markin-carreras/index.html', page_markin_en),
    ('about/meet-the-team/index.html', lambda: page_team('en')),
    ('es/sobre-nosotros/equipo/index.html', lambda: page_team('es')),
] + city_pages(['houston'], with_index=False) + city_pages(E_CITIES)


def main():
    only = set(sys.argv[1:])
    for rel, fn in PAGES:
        if only and rel not in only:
            continue
        write(rel, fn())
        print('wrote', rel)


if __name__ == '__main__':
    main()
