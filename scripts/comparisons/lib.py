"""Single-feature app comparisons. Facts read from each Shopify App Store listing on 2026-12-10."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from posts_lib import INSTALL, size, note
from post_from_template import make, ROOT
D, ISO, SHORT = 'December 10, 2026', '2026-12-10', 'Dec 10, 2026'
ALL = []   # (slug, dir, title, blurb, feature slugs)
A = lambda h, n: f'<a href="https://apps.shopify.com/{h}" target="_blank" rel="noopener noreferrer">{n}</a>'
US = A('smart-checkout-widgets', 'Smart Checkout Widgets')
F = lambda s, t: f'<a href="/features/{s}/">{t}</a>'
L = lambda items: '<ul>\n' + '\n'.join(f'<li>{x}</li>' for x in items) + '\n</ul>'
NO = 'Not listed'
def table(head, rows):
    return '<div class="table-wrap"><table>\n<thead><tr>' + ''.join(f'<th scope="col">{h}</th>' for h in head) + '</tr></thead>\n<tbody>\n' + '\n'.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '\n</tbody></table></div>'
def bars(title, rows, cap):
    mx = max(v for _, v in rows)
    r = ''.join(f'  <div class="post-bars__row{" is-us" if n.startswith("Smart Checkout") else ""}"><span>{n}</span><div class="post-bars__bar"><i style="--v:{max(v/mx,.004):.3f}"></i>{"Free" if v == 0 else f"${v:,.2f}".replace(".00","")}</div></div>\n' for n, v in rows)
    return f'<figure class="post-bars">\n  <p class="post-bars__title">{title}</p>\n{r}  <figcaption>{cap}</figcaption>\n</figure>'
def dis(n): return f'<p class="disclosure">We make Smart Checkout Widgets, {"one of the two apps here" if n == 1 else "one of the apps here"}. Prices and features come from each app\'s Shopify App Store listing on {D}. "Not listed" means the listing doesn\'t mention it, and the app may still do it. Check each listing before you buy.</p>'
def src(hs): return '<h2>Sources</h2>\n<ul class="source-list">\n' + '\n'.join(f'<li>{A(h, n)}, Shopify App Store, {D}</li>' for h, n in hs + [('smart-checkout-widgets', 'Smart Checkout Widgets')]) + '\n</ul>'
def write(slug, d, title, desc, deck, body, faqs, feats, blurb, label):
    if len(title) > 60 or len(desc) > 160: print("long", slug, len(title), len(desc))
    mins = max(3, round(len(re.sub('<[^>]+>', ' ', body).split()) / 200))
    ctas = [INSTALL, f'<a class="btn btn-secondary" href="/features/{feats[0]}/">{label}</a>']
    alt = f'Paper-cut illustration for {title}'.replace('"', '')
    out = make(slug, title, desc, 'compare', slug, alt, ISO, f'Published {D}', body, faqs, ctas, outdir=d)
    s = out.read_text()
    s = s.replace('/images/og/hide-cash-on-delivery-shopify-checkout.webp', f'/images/og/{slug}.webp')
    s = s.replace('Checkout payment step with Cash on Delivery hidden by a rule for carts over $500', alt)
    s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{ISO}"', s)
    s = s.replace('</h1>\n', f'</h1>\n        <p>{deck}</p>\n', 1)
    s = s.replace('<span>Smart Checkout Widgets</span>', f'<span>{mins} min read</span>', 1)
    w, h = size(slug)
    s = re.sub(r'(      </div>\n)(    </section>\n    <section class="post-layout">)', lambda m: m[1] + f'      <figure class="post-cover"><img src="/images/blog/{slug}.webp" width="{w}" height="{h}" alt="{alt}" fetchpriority="high"></figure>\n' + m[2], s, count=1)
    if d == 'compare':
        s = s.replace('<a href="/blog/" style="color: inherit;">All articles</a>', '<a href="/compare/" style="color: inherit;">All comparisons</a>')
    s = s.replace('<a class="btn btn-secondary" href="/blog/">More articles</a>', '<a class="btn btn-secondary" href="/compare/">More comparisons</a>')
    out.write_text(s)
    ALL.append((slug, d, title, blurb, feats))
def vs(slug, app, handle, title, desc, deck, short, rows, mid, them, us, rest, faqs, feats, blurb, label='See the feature'):
    body = f'''
<p><strong>Short answer:</strong> {short}</p>
{dis(1)}
<h2>{app} and Smart Checkout Widgets side by side</h2>
{table(['', A(handle, app), US], rows)}
{mid}
<h2>Choose {app} if</h2>
{L(them)}
<h2>Choose Smart Checkout Widgets if</h2>
{L(us)}
<h2>What else is in the price</h2>
{rest}
{src([(handle, app)])}
'''
    write('smart-checkout-widgets-vs-' + slug, 'compare', title, desc, deck, body, faqs, feats, blurb, label)
def best(slug, title, desc, deck, short, h2, head, rows, mid, notes, rest, faqs, hs, feats, blurb, label='See the feature'):
    body = f'''
<p><strong>Short answer:</strong> {short}</p>
{dis(2)}
<h2>{h2}</h2>
{table(head, rows)}
{mid}
<h2>Which one fits</h2>
''' + '\n'.join(f'<h3>{a}</h3>\n<p>{b}</p>' for a, b in notes) + f'''
<h2>One job, or the whole checkout</h2>
{rest}
{src(hs)}
'''
    write(slug, 'blog', title, desc, deck, body, faqs, feats, blurb, label)
