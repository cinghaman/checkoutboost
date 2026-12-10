#!/usr/bin/env python3
"""Builds every comparison and lists them in compare/, blog/, sitemap.xml, llms.txt and on the feature pages.
   python3 scripts/comparisons/run.py [--og]"""
import sys, json, re, html, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import lib, roundups, versus
from lib import ALL, ROOT, ISO, SHORT
from PIL import Image
from urllib.parse import urlencode
SITE = 'https://smartcheckoutwidgets.com'
url = lambda p: f'/{p[1]}/{p[0]}/'
esc = lambda s: html.escape(s, quote=False)
ALL.sort(key=lambda p: (p[0] != 'shopify-apps-one-vs-many-2027', p[1] == 'compare'))   # cost guide, roundups, head-to-heads
def card(p): return f'          <article class="arch-card"><a class="arch-card__media" href="{url(p)}" tabindex="-1" aria-hidden="true"><img src="/images/blog/thumb/{p[0]}.webp" width="640" height="357" alt="" loading="lazy" decoding="async"></a><div class="arch-card__body"><p class="arch-card__date"><time datetime="{ISO}">{SHORT}</time></p><h3 class="arch-card__title"><a href="{url(p)}">{esc(p[2])}</a></h3><p class="arch-card__blurb">{esc(p[3])}</p></div></article>\n'
def block(f, a, b, body, anchor):
    f = ROOT / f; s = f.read_text(); x = a + '\n' + body + b + '\n'
    if a in s: s = re.sub(re.escape(a) + r'.*?' + re.escape(b) + r'\n', lambda _: x, s, flags=re.S)
    else:
        assert s.count(anchor) >= 1, (f, anchor); s = s.replace(anchor, x + anchor, 1)
    f.write_text(s)
# compare/
f = ROOT / 'compare/index.html'; s = f.read_text()
first = '        <div class="arch-grid arch-grid--3">\n'
sec = lambda i, t, d, ps: f'      <section class="arch-topic" id="{i}" aria-labelledby="{i}-heading">\n        <h2 id="{i}-heading" class="arch-section__title">{t}</h2>\n{first}' + ''.join(card(p) for p in ps) + '        </div>\n      </section>\n'
body = sec('versus', 'Smart Checkout Widgets, head to head', '', [p for p in ALL if p[1] == 'compare']) + sec('roundups', 'Best apps for each job', '', [p for p in ALL if p[1] == 'blog'])
block('compare/index.html', '      <!-- comparisons -->', '      <!-- /comparisons -->', body, '      <section class="arch-topic" aria-label="Comparisons">')
s = f.read_text()
if 'More comparisons' not in s: s = s.replace('<section class="arch-topic" aria-label="Comparisons">\n', '<section class="arch-topic" aria-label="Comparisons">\n        <h2 class="arch-section__title">More comparisons</h2>\n', 1)
def reld(m):
    d = json.loads(m[1]); il = d.get('mainEntity')
    if not il or il.get('@type') != 'ItemList': return m[0]
    mine = {SITE + url(p) for p in ALL}
    old = [x for x in il['itemListElement'] if x['url'] not in mine]
    new = [{'@type': 'ListItem', 'url': SITE + url(p), 'name': p[2]} for p in ALL] + old
    il['itemListElement'] = [{**{'@type': 'ListItem', 'position': i + 1}, 'url': x['url'], 'name': x['name']} for i, x in enumerate(new)]
    return '<script type="application/ld+json">\n' + json.dumps(d, ensure_ascii=False, indent=2) + '\n  </script>'
s = re.sub(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', reld, s, flags=re.S); f.write_text(s)
# blog/
f = ROOT / 'blog/index.html'; s = f.read_text()
s = re.sub(r'          <!-- comparisons -->\n.*?          <!-- /comparisons -->\n', '', s, flags=re.S)
h = s.index('id="comparisons-heading"'); g = s.index('<div class="arch-grid arch-grid--3">\n', h) + len('<div class="arch-grid arch-grid--3">\n')
posts = [p for p in ALL if p[1] == 'blog']
s = s[:g] + '          <!-- comparisons -->\n' + ''.join(card(p) for p in posts) + '          <!-- /comparisons -->\n' + s[g:]
def blogld(m):
    d = json.loads(m[1]); hit = [x for x in d.get('@graph', []) if x.get('@type') == 'ItemList']
    if not hit: return m[0]
    mine = {SITE + url(p) for p in ALL}; il = hit[0]
    items = [(SITE + url(p), p[2]) for p in posts] + [(x['url'], x['name']) for x in il['itemListElement'] if x['url'] not in mine]
    il['itemListElement'] = [{'@type': 'ListItem', 'position': i + 1, 'url': u, 'name': n} for i, (u, n) in enumerate(items)]
    return '<script type="application/ld+json">\n' + json.dumps(d, ensure_ascii=False, indent=2) + '\n  </script>'
f.write_text(re.sub(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', blogld, s, flags=re.S))
# sitemap, llms
block('sitemap.xml', '  <!-- comparisons -->', '  <!-- /comparisons -->', ''.join(f'  <url>\n    <loc>{SITE}{url(p)}</loc>\n    <lastmod>{ISO}</lastmod>\n  </url>\n' for p in ALL), '</urlset>')
block('llms.txt', '## Smart Checkout Widgets against single-feature apps (checked December 10, 2026)', '(End of single-feature comparisons.)', '\n' + ''.join(f'- [{p[2]}]({SITE}{url(p)}): {p[3]}\n' for p in ALL) + '\n', '## App comparisons for 2027')
# feature pages read this
m = {}
for p in ALL:
    for x in p[4]: m.setdefault(x, []).append([url(p), p[2]])
(ROOT / 'scripts/features/comparisons.json').write_text(json.dumps(m, indent=1, ensure_ascii=False) + '\n')
if '--og' in sys.argv:
    for p in ALL:
        png = ROOT / 'images/og/_.png'
        q = urlencode({'title': esc(p[2]), 'art': '../blog/' + p[0], 'eyebrow': 'App comparison'})
        subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless=new', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1200,675', f'--screenshot={png}', f'file://{ROOT}/scripts/features/og.html?{q}'], check=True, capture_output=True)
        Image.open(png).convert('RGB').crop((0, 0, 1200, 675)).save(ROOT / f'images/og/{p[0]}.webp', quality=86, method=6); png.unlink()
print(len(ALL), 'comparisons')
