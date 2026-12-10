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


PAGES = [
    ('about/markin-carreras/index.html', page_markin_en),
]


def main():
    only = set(sys.argv[1:])
    for rel, fn in PAGES:
        if only and rel not in only:
            continue
        write(rel, fn())
        print('wrote', rel)


if __name__ == '__main__':
    main()
