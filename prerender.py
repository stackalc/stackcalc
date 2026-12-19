"""Builds src/<lang>/<page> from tpl/ by rendering each page in a headless browser,
so search engines get the translated text in the HTML. Run once after editing tpl/."""
import os, re, shutil, threading, http.server, functools
from playwright.sync_api import sync_playwright
from meta import LANGS, PAGES, META

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, 'src')
TMP = os.path.join(ROOT, '_tmp')

shutil.rmtree(TMP, ignore_errors=True)
shutil.copytree(os.path.join(SRC, 'assets'), os.path.join(TMP, 'assets'))
shutil.copytree(os.path.join(SRC, 'data'), os.path.join(TMP, 'data'))
for l in LANGS:
    os.makedirs(os.path.join(TMP, l))
    for p in PAGES:
        s = open(os.path.join(ROOT, 'tpl', p), encoding='utf-8').read()
        s = s.replace('<html lang="en" data-lang="en">', f'<html lang="{l}" data-lang="{l}">')
        open(os.path.join(TMP, l, p), 'w', encoding='utf-8').write(s)

h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=TMP)
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8799), h)
threading.Thread(target=srv.serve_forever, daemon=True).start()

def head(l, p):
    title, desc = META[p][l]
    path = lambda lang: f'__DOMAIN__/{lang}/' + ('' if p == 'index.html' else p)
    alt = ''.join(f'<link rel="alternate" hreflang="{x}" href="{path(x)}">\n' for x in LANGS)
    alt += f'<link rel="alternate" hreflang="x-default" href="{path("en")}">\n'
    return (f'<meta name="description" content="{desc}">\n<link rel="canonical" href="{path(l)}">\n' + alt +
            '<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">\n<!--ADSENSE-->'), title

with sync_playwright() as pw:
    b = pw.chromium.launch()
    for l in LANGS:
        os.makedirs(os.path.join(SRC, l), exist_ok=True)
        for p in PAGES:
            pg = b.new_page(viewport={'width': 1280, 'height': 900})
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(f'http://127.0.0.1:8799/{l}/{p}')
            pg.wait_for_timeout(1200)
            html = '<!DOCTYPE html>\n' + pg.evaluate('document.documentElement.outerHTML')
            pg.close()
            assert not errs, (l, p, errs)
            extra, title = head(l, p)
            html = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', html, flags=re.S)
            html = re.sub(r'<meta name="description"[^>]*>\s*', '', html)
            html = re.sub(r'<meta name="claude:search"[^>]*>\s*', '', html)
            html = html.replace('<!--HEADEXTRA-->', extra)
            html = re.sub(r'<div class="ad"[^>]*>.*?</div>\s*', '', html, flags=re.S)
            legal = '../it/' if l == 'it' else '../en/'
            html = html.replace('__LEGAL__', legal)
            open(os.path.join(SRC, l, p), 'w', encoding='utf-8').write(html)
            print(l, p, len(html))
    b.close()
srv.shutdown()
shutil.rmtree(TMP)
