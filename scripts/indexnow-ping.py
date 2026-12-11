#!/usr/bin/env python3
"""Tell IndexNow (Bing, Yandex, Seznam, Naver...) about every URL of the live sitemap.

Runs after each production deploy (.github/workflows/indexnow.yml). By hand:
    python3 scripts/indexnow-ping.py            # sends
    python3 scripts/indexnow-ping.py --dry-run  # only lists what it would send

The key is public by design: it is served at https://www.carreraslawfirm.com/<KEY>.txt so IndexNow can check
that the site owns it. If you change it, rename that file too.
"""
import json, re, sys, urllib.request, urllib.error

KEY = '6d6410c6f555dec68900234f090a2cce'
HOST = 'www.carreraslawfirm.com'
SITEMAP = f'https://{HOST}/sitemap.xml'
ENDPOINT = 'https://api.indexnow.org/indexnow'
UA = {'User-Agent': 'carreraslawfirm-indexnow/1.0'}


def fetch(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
            return r.status, r.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        return e.code, ''


def main():
    dry = '--dry-run' in sys.argv
    status, key_body = fetch(f'https://{HOST}/{KEY}.txt')
    if status != 200 or key_body.strip() != KEY:
        sys.exit(f'The key file https://{HOST}/{KEY}.txt is not live yet (status {status}); nothing sent.')
    _, xml = fetch(SITEMAP)
    urls = [u for u in re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', xml) if u.startswith(f'https://{HOST}/')]
    if not urls:
        sys.exit('The sitemap has no URLs; nothing sent.')
    print(f'{len(urls)} URLs from {SITEMAP}')
    if dry:
        print('\n'.join(urls))
        return
    body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': f'https://{HOST}/{KEY}.txt',
                       'urlList': urls[:10000]}).encode()
    req = urllib.request.Request(ENDPOINT, data=body, method='POST',
                                 headers={**UA, 'Content-Type': 'application/json; charset=utf-8'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            print(f'IndexNow answered {r.status} (200 or 202 = received)')
    except urllib.error.HTTPError as e:
        sys.exit(f'IndexNow answered {e.code}: {e.read().decode("utf-8", "replace")[:300]}')


if __name__ == '__main__':
    main()
