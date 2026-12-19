"""Cloudflare Pages build step: copies src/ to dist/, fills in config.json, writes sitemap, robots and ads.txt.
Build command: python3 build.py   Output directory: dist"""
import json, os, shutil, datetime
from meta import LANGS, PAGES

ROOT = os.path.dirname(os.path.abspath(__file__))
cfg = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8'))
dom = cfg['domain'].rstrip('/')
ads = cfg.get('adsense_client', '').strip()
DIST = os.path.join(ROOT, 'dist')
shutil.rmtree(DIST, ignore_errors=True)
shutil.copytree(os.path.join(ROOT, 'src'), DIST)

tag = (f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ads}" '
       f'crossorigin="anonymous"></script>') if ads else ''
for d, _, files in os.walk(DIST):
    for f in files:
        if f.endswith('.html'):
            p = os.path.join(d, f)
            s = open(p, encoding='utf-8').read()
            s = (s.replace('__DOMAIN__', dom).replace('__OWNER__', cfg['owner'])
                  .replace('__EMAIL__', cfg['email']).replace('<!--ADSENSE-->', tag))
            open(p, 'w', encoding='utf-8').write(s)

today = datetime.date.today().isoformat()
url = lambda l, p: f'{dom}/{l}/' + ('' if p == 'index.html' else p)
xml = ['<?xml version="1.0" encoding="UTF-8"?>',
       '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for p in PAGES:
    for l in LANGS:
        alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{url(x, p)}"/>' for x in LANGS)
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{url("en", p)}"/>'
        xml.append(f'<url><loc>{url(l, p)}</loc><lastmod>{today}</lastmod>{alts}</url>')
xml.append('</urlset>')
open(os.path.join(DIST, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(xml))
open(os.path.join(DIST, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {dom}/sitemap.xml\n')
if ads:
    pub = ads.replace('ca-', '')
    open(os.path.join(DIST, 'ads.txt'), 'w').write(f'google.com, {pub}, DIRECT, f08c47fec0942fa0\n')
print('built', DIST, 'adsense' if ads else 'no adsense yet')
