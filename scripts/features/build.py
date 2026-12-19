#!/usr/bin/env python3
"""Builds /features/ (one page per feature, plus the index) and lists them in sitemap.xml and llms.txt.
   python3 scripts/features/build.py          pages, markdown copies, sitemap and llms.txt
   python3 scripts/features/build.py --og     share images too (needs Google Chrome)"""
import html, json, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from data_a import PAGES, BASIC, PLUS
import data_b, data_c
ROOT = Path(__file__).resolve().parents[2]
SITE, TODAY, V = 'https://smartcheckoutwidgets.com', '2026-12-10', '20261210'
APP = 'https://apps.shopify.com/smart-checkout-widgets'
for p in PAGES:
    if p['group'] == 'delivery': p['group'] = 'rules'
GROUPS = [('rules', 'Payment, shipping and delivery', 'Decide which methods each shopper sees, and let them choose the day. On Shopify Basic and up.'),
 ('grow', 'Grow the order', 'Gifts, offers and goals that give shoppers a reason to add one more thing.'),
 ('trust', 'Build trust', 'Answer doubts where they come up, in checkout and after it.'),
 ('collect', 'Ask and collect', 'Get the details you need before the order is placed. Shopify Plus checkout.'),
 ('after', 'After the order', 'Make the Thank you and Order status pages do some work.'),
 ('accounts', 'Customer accounts', 'Give signed-in customers a reason to come back. On paid plans.'),
 ('run', 'Run your checkout', 'Brand it, measure it and ask it questions.')]
# Reading order on the index; pages inside a group keep the order they were written in.
BY = {p['slug']: p for p in PAGES}
_c = Path(__file__).with_name('comparisons.json')
COMPARE = json.loads(_c.read_text()) if _c.exists() else {}   # written by scripts/comparisons/run.py
J = ['Product page', 'Cart', 'Checkout', 'Thank you', 'Order status', 'Account']
home = (ROOT / 'index.html').read_text()
NAV = re.search(r'  <a class="skip-link".*?</nav>\n', home, re.S)[0].replace('href="/#features">Features', 'href="/features/">Features')
FOOT = re.search(r'  <footer class="footer">.*?</body>', home, re.S)[0]
e = lambda s: html.escape(re.sub(r'<[^>]+>', '', s), quote=True)
plain = lambda s: re.sub(r'<[^>]+>', '', s)
INSTALL = f'<a class="btn btn--primary" href="{APP}" target="_blank" rel="noopener noreferrer">Install free on Shopify</a>'

def head(title, desc, path, img, alt, graph, md):
    u = SITE + path
    full = title if 'Smart Checkout' in title else title + (' | Smart Checkout Widgets' if len(title) < 40 else '')
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <script src="/assets/js/consent.js?v=20261208" defer></script>
  <script>document.documentElement.classList.add("js")</script>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{e(full)}</title>
  <meta name="description" content="{e(desc)}">
  <meta name="robots" content="index,follow,max-image-preview:large">
  <link rel="canonical" href="{u}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{u}">
  <meta property="og:site_name" content="Smart Checkout Widgets">
  <meta property="og:locale" content="en_US">
  <meta property="og:image" content="{SITE}{img}">
  <meta property="og:image:secure_url" content="{SITE}{img}">
  <meta property="og:image:type" content="image/webp">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="675">
  <meta property="og:image:alt" content="{e(alt)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title)}">
  <meta name="twitter:description" content="{e(desc)}">
  <meta name="twitter:image" content="{SITE}{img}">
  <meta name="twitter:image:alt" content="{e(alt)}">
  <link rel="icon" href="/images/smart_widget_icon_for_shopify.jpg">
  <link rel="apple-touch-icon" href="/images/smart_widget_icon_for_shopify.jpg">
  <link rel="alternate" type="text/markdown" href="{md}" title="This page as Markdown">
  <link rel="alternate" type="text/plain" href="/llms.txt" title="LLM site context">
  <link rel="stylesheet" href="/assets/fonts/fonts.css?v=20261208">
  <link rel="stylesheet" href="/style.css?v=20261125e">
  <link rel="stylesheet" href="/assets/css/features.css?v={V}">
  <script type="application/ld+json">
{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1).replace("</", "<" + chr(92) + "/")}
  </script>
</head>
<body class="page-feature">
'''
ORG = {"@type": "Organization", "@id": SITE + "/#organization", "name": "Smart Checkout Widgets", "url": SITE + "/", "logo": SITE + "/images/smart_widget_icon_for_shopify.jpg", "sameAs": [APP]}
def crumbs(*x): return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(x)]}
FOOT_S = FOOT.replace('</body>', f'  <script src="/assets/js/features.js?v={V}" defer></script>\n</body>')
CTA = f'''    <section class="cta"><div class="container"><div class="cta__panel">
      <h2 class="cta__title">Try it on <em>your store</em>.</h2>
      <p class="cta__sub">Free for up to 100 orders a month. Paid plans start at $29 with a 7-day free trial.</p>
      <div style="display:flex;gap:var(--space-sm);justify-content:center;flex-wrap:wrap">{INSTALL}<a class="btn btn--ghost" href="/#pricing">See plans</a></div>
    </div></div></section>
  </main>
'''
def tags(p):
    plus = p['sp'] == PLUS
    sp = 'Shopify Plus' if plus else 'Shopify Basic and up'
    ap = {'Pro': 'Pro plan', 'Growth, Advanced and Pro': 'From $29 a month'}.get(p['ap'], 'Free plan included')
    return f'<span class="feature__plan{" feature__plan--plus" if plus else ""}">{sp}</span><span class="feature__plan" style="color:#5430e0;background:var(--color-accent-tint)">{ap}</span>'
def card(p):
    plus = p['sp'] == PLUS
    return f'''<a class="lp-card" href="/features/{p['slug']}/"><img src="/images/features/{p['slug']}.webp" alt="" width="1024" height="688" loading="lazy" decoding="async"><div><h3>{p['name']}</h3><p>{p['card']}</p><span class="feature__plan{" feature__plan--plus" if plus else ""}">{'Shopify Plus' if plus else 'Basic and up'}</span></div></a>'''

def faqs(p):
    n = p['name']
    q1 = (f'Do I need Shopify Plus for {n.lower() if n != "Sidekick and AI assistants" else "AI assistants"}?',
      'Yes. Shopify only lets apps add to the checkout page on Plus, so this feature needs a Plus store.' if p['sp'] == PLUS else
      'Only for the checkout page itself. The Thank you and Order status pages work on Shopify Basic and up.' if 'Plus for' in p['sp'] else
      'No. It works on Basic, Shopify, Advanced and Plus' + (', with Shopify’s new customer accounts' if 'accounts' in p['sp'] else '') + '. Shopify’s own Starter plan cannot run it.')
    q2 = ('What does it cost?', {'Pro': 'It is part of the Pro plan at $99 a month, or $950.40 a year, with unlimited orders and a 7-day free trial.', 'Growth, Advanced and Pro': 'It is included from the Growth plan at $29 a month, for up to 1,000 orders, with a 7-day free trial.'}.get(p['ap'], 'It is on every plan. The free Starter plan covers up to 100 orders a month, and Growth is $29 a month for up to 1,000.' + (' Showing it on customer account pages needs Growth or higher.' if 'account pages' in p['ap'] else '')))
    return p['faq'] + [q1, q2]

def build(p):
    s = p['slug']; path = f'/features/{s}/'; url, scene = p['scene'](); fq = faqs(p); n = len(p['demo'])
    og = f'/images/og/features/{s}.webp'
    graph = [ORG,
      {"@type": "WebPage", "@id": SITE + path + "#page", "url": SITE + path, "name": p['title'], "description": p['desc'], "inLanguage": "en", "dateModified": TODAY, "primaryImageOfPage": SITE + og, "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Smart Checkout Widgets"}, "about": {"@id": SITE + "/#app"}},
      {"@type": "SoftwareApplication", "@id": SITE + "/#app", "name": "Smart Checkout Widgets", "applicationCategory": "BusinessApplication", "operatingSystem": "Shopify", "url": SITE + "/", "image": SITE + f"/images/features/{s}.webp", "description": p['what'], "featureList": [a + ': ' + b for a, b in p['can']], "publisher": {"@id": SITE + "/#organization"},
       "offers": {"@type": "Offer", "price": {'Pro': '99', 'Growth, Advanced and Pro': '29'}.get(p['ap'], '0'), "priceCurrency": "USD", "url": APP}},
      crumbs(('Home', '/'), ('Features', '/features/'), (p['name'], path)),
      {"@type": "HowTo", "name": f"How to set up {p['name'].lower()} on Shopify", "step": [{"@type": "HowToStep", "position": i + 1, "text": x} for i, x in enumerate(p['steps'])]},
      {"@type": "FAQPage", "@id": SITE + path + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in fq]}]
    where = p.get('where') or ', '.join(p['on']) if p['on'] else ('Inside the app' if s == 'results' else 'Shopify admin and your AI assistant')
    journey = '' if not p['on'] else '<ol class="lp-journey" aria-label="Where it shows in the buying journey">' + ''.join(f'<li{" class=is-here" if x in p["on"] else ""}>{x}{"<span class=visually-hidden> (here)</span>" if x in p["on"] else ""}</li>' for x in J) + '</ol>'
    what_h = 'What are' if p['name'].endswith('s') and s not in ('results', 'reorder-items', 'vip-status') else 'What is'
    nm = p['name'] if s in ('vip-status', 'results', 'ai-assistants') else p['name'].lower()
    what_h = {'order-help': 'What is the Get help button?', 'reorder-items': 'What does Reorder items do?', 'results': 'What is the Results page?', 'ai-assistants': 'How do AI assistants work with checkout?', 'return-window': 'What is the Return window block?', 'discount-code': 'What is the Discount code block?', 'accordion': 'What is the accordion FAQ?', 'progress-bar': 'What is a cart progress bar?', 'custom-banner': 'What is a custom banner?', 'consent-check': 'What is a consent check?', 'post-purchase-survey': 'What is a post-purchase survey?'}.get(s, f'{what_h} {nm}?')
    links = f'<a href="/docs/#{p["docs"]}">Documentation</a>' + ''.join(f'<a href="/blog/{b}/">{t}</a>' for b, t in p['blog']) + ''.join(f'<a href="{u}">{t}</a>' for u, t in COMPARE.get(s, []))
    out = head(p['title'], p['desc'], path, og, plain(p['h1']) + ' Smart Checkout Widgets', graph, f'/features/{s}.md') + NAV + f'''
  <main id="main-content">
    <section class="lp-hero"><div class="container">
      <nav class="lp-crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><a href="/features/">Features</a><span aria-hidden="true">/</span><span aria-current="page">{p['name']}</span></nav>
      <div class="lp-hero__grid">
        <div>
          <div class="lp-tags">{tags(p)}</div>
          <h1 class="lp-h1">{p['h1']}</h1>
          <p class="lp-sub">{p['sub']}</p>
          <div class="hero__ctas">{INSTALL}<a class="btn btn--ghost" href="#walkthrough">See how it works</a></div>
        </div>
        <figure class="lp-art"><img src="/images/features/{s}.webp" alt="Paper-cut illustration for {e(p['name'].lower())}" width="1024" height="688" fetchpriority="high"></figure>
      </div>
    </div></section>

    <section class="lp-sec" id="walkthrough" style="padding-top:0;scroll-margin-top:100px"><div class="container">
      <h2 class="visually-hidden">How {e(p['name'].lower())} works, step by step</h2>
      {journey}
      <div class="demo">
        <div class="demo__col">
          <ol class="demo__steps">{''.join(f'<li><button type="button" class="demo__step"{" aria-current=step" if i == 0 else ""}><strong>{a}</strong><span>{b}</span><i></i></button></li>' for i, (a, b) in enumerate(p['demo']))}</ol>
          <div class="demo__foot"><button type="button" class="demo__play" aria-label="Play walkthrough"><svg class="i-play" viewBox="0 0 12 12" fill="currentColor" aria-hidden="true"><path d="M2 1l9 5-9 5z"/></svg><svg class="i-pause" viewBox="0 0 12 12" fill="currentColor" aria-hidden="true"><path d="M2 1h3v10H2zM7 1h3v10H7z"/></svg></button><span>* Artist’s impression. Your store’s theme, fonts and colours will differ.</span></div>
        </div>
        <figure class="stage" role="img" aria-label="{e('Animated walkthrough: ' + ' '.join(a + '. ' + b for a, b in p['demo']))}"><div class="stage__frame" aria-hidden="true"><div class="stage__bar"><i></i><i></i><i></i><span>{url}</span></div><div class="stage__view"><div class="stage__cam">{scene}<div class="stage__cursor"><svg viewBox="0 0 24 24" width="26" height="26"><path d="M4 2l15 11-7 1.2 4 7-3 1.6-3.9-7L4 20z" fill="#17132b" stroke="#fff" stroke-width="1.5" stroke-linejoin="round"/></svg></div></div></div></div></figure>
      </div>
    </div></section>

    <section class="lp-sec lp-answer"><div class="container lp-answer__grid">
      <div><h2 class="lp-h2">{what_h}</h2><p>{p['what']}</p></div>
      <dl class="lp-facts"><div><dt>Shows on</dt><dd>{where}</dd></div><div><dt>Shopify plan</dt><dd>{p['sp']}</dd></div><div><dt>App plan</dt><dd>{p['ap']}</dd></div><div><dt>Setup</dt><dd>{p['setup']}</dd></div></dl>
    </div></section>

    <section class="lp-sec"><div class="container">
      <h2 class="lp-h2">What you can do with it</h2>
      <ul class="lp-can">{''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in p['can'])}</ul>
    </div></section>

    <section class="lp-sec" style="padding-top:0"><div class="container">
      <h2 class="lp-h2">When to use it</h2>
      <div class="table-wrap"><table class="lp-uses"><thead><tr><th scope="col">If you have</th><th scope="col">Try this</th></tr></thead><tbody>{''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in p['uses'])}</tbody></table></div>
    </div></section>

    <section class="lp-sec lp-answer"><div class="container lp-two">
      <div><h2 class="lp-h2">How to set it up</h2><ol class="lp-steps">{''.join(f'<li><span>{x}</span></li>' for x in p['steps'])}</ol></div>
      <div><h2 class="lp-h2">Good to know</h2><ul class="lp-know">{''.join(f'<li>{x}</li>' for x in p['know'])}</ul><p class="lp-links">{links}</p></div>
    </div></section>

    <section class="lp-sec lp-faq" id="faq"><div class="container">
      <h2 class="lp-h2">Questions</h2>
      <div class="faq-list">{''.join(f'<details class="faq-item"><summary>{q}</summary><p>{a}</p></details>' for q, a in fq)}</div>
    </div></section>

    <section class="lp-sec" style="padding-top:0"><div class="container">
      <h2 class="lp-h2">Goes well with</h2>
      <div class="lp-cards lp-cards--{len(p['rel'])}">{''.join(card(BY[r]) for r in p['rel'])}</div>
      <p class="lp-note"><a href="/features/">All features</a></p>
    </div></section>
{CTA}''' + FOOT_S + '\n</html>\n'
    (ROOT / 'features' / f'{s}.html').write_text(out)
    md = f"# {plain(p['title'])}\n\n> {p['what']}\n\n- Page: {SITE}{path}\n- Shows on: {where}\n- Shopify plan: {p['sp']}\n- App plan: {p['ap']}\n- Setup: {p['setup']}\n- Install: {APP}\n- Last reviewed: {TODAY}\n\n## How it works\n\n" + ''.join(f'{i+1}. **{a}.** {b}\n' for i, (a, b) in enumerate(p['demo'])) + '\n## What you can do\n\n' + ''.join(f'- **{a}:** {b}\n' for a, b in p['can']) + '\n## When to use it\n\n' + ''.join(f'- {a}: {b}\n' for a, b in p['uses']) + '\n## Set it up\n\n' + ''.join(f'{i+1}. {x}\n' for i, x in enumerate(p['steps'])) + '\n## Good to know\n\n' + ''.join(f'- {x}\n' for x in p['know']) + '\n## Questions\n\n' + ''.join(f'### {q}\n\n{a}\n\n' for q, a in fq)
    (ROOT / 'features' / f'{s}.md').write_text(md.rstrip() + '\n')

def index():
    title, desc = 'Shopify Checkout App Features and Widgets', f'Every Smart Checkout Widgets feature with an animated walkthrough: payment and shipping rules, delivery dates, gifts, upsells, order editing and accounts.'
    intro = 'Smart Checkout Widgets is a Shopify app that customizes checkout and the pages around it. It hides, renames and reorders payment and shipping methods, adds delivery dates, free gifts, upsells, surveys and order editing, and improves customer accounts. Most features work on Shopify Basic and up. Checkout-page widgets need Shopify Plus.'
    graph = [ORG, {"@type": "CollectionPage", "@id": SITE + "/features/#page", "url": SITE + "/features/", "name": title, "description": desc, "dateModified": TODAY, "mainEntity": {"@type": "ItemList", "numberOfItems": len(PAGES), "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p['name'], "url": f"{SITE}/features/{p['slug']}/"} for i, p in enumerate(ordered())]}}, crumbs(('Home', '/'), ('Features', '/features/'))]
    out = head(title, desc, '/features/', '/images/og/features/index.webp', 'Everything your Shopify checkout can do', graph, '/features/index.md') + NAV + f'''
  <main id="main-content">
    <section class="lp-hero"><div class="container"><div class="lp-hero__grid">
      <div><h1 class="lp-h1">Everything your checkout <em>could be doing</em>.</h1>
        <p class="lp-sub">{len(PAGES)} features, from the product page to the customer’s account. Pick one and watch it work.</p>
        <div class="hero__ctas">{INSTALL}<a class="btn btn--ghost" href="/#pricing">See plans</a></div></div>
      <figure class="lp-art"><img src="/images/features/index.webp" alt="Paper-cut pop-up book of a shop checkout with gifts, a calendar and a delivery van" width="1024" height="688" fetchpriority="high"></figure>
    </div></div></section>
    <section class="lp-sec lp-answer"><div class="container"><h2 class="lp-h2">What is Smart Checkout Widgets?</h2><p>{intro}</p></div></section>
''' + ''.join(f'''    <section class="lp-sec lp-group" id="{g}"{' style="padding-top:var(--space-3xl)"' if i == 0 else ''}><div class="container"><h2 class="lp-h2">{t}</h2><p>{d}</p><div class="lp-cards lp-cards--{sum(p['group'] == g for p in PAGES)}">{''.join(card(p) for p in PAGES if p['group'] == g)}</div></div></section>
''' for i, (g, t, d) in enumerate(GROUPS)) + CTA + FOOT_S + '\n</html>\n'
    (ROOT / 'features/index.html').write_text(out)
    (ROOT / 'features/index.md').write_text(f'# {title}\n\n> {intro}\n' + ''.join(f'\n## {t}\n\n{d}\n\n' + ''.join(f"- [{p['name']}]({SITE}/features/{p['slug']}/): {p['desc']}\n" for p in PAGES if p['group'] == g) for g, t, d in GROUPS))
def ordered(): return [p for g, *_ in GROUPS for p in PAGES if p['group'] == g]

def between(path, start, end, body, anchor):
    f = ROOT / path; s = f.read_text(); block = start + '\n' + body + end + '\n'
    s = re.sub(re.escape(start) + r'.*?' + re.escape(end) + r'\n', lambda _: block, s, flags=re.S) if start in s else s.replace(anchor, block + anchor, 1)
    assert start in s, path
    f.write_text(s)

if '--og' in sys.argv:
    out = ROOT / 'images/og/features'; out.mkdir(parents=True, exist_ok=True)
    from PIL import Image
    from urllib.parse import urlencode
    for s, h1 in [(p['slug'], p['h1']) for p in PAGES] + [('index', 'Everything your checkout <em>could be doing</em>.')]:
        q = urlencode({'title': h1, 'art': s, 'eyebrow': BY[s]['name'] if s in BY else 'Features'})
        png = '/tmp/claude-og.png' if False else str(out / '_.png')
        subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless=new', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1200,675', f'--screenshot={png}', f'file://{ROOT}/scripts/features/og.html?{q}'], check=True, capture_output=True)
        Image.open(png).convert('RGB').crop((0, 0, 1200, 675)).save(out / f'{s}.webp', quality=86, method=6); Path(png).unlink()
for p in PAGES: build(p)
index()
urls = ['/features/'] + [f"/features/{p['slug']}/" for p in ordered()]
between('sitemap.xml', '  <!-- features -->', '  <!-- /features -->', ''.join(f'  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n  </url>\n' for u in urls), '</urlset>')
between('llms.txt', '## Features and widgets', '(Each feature page is also available as Markdown: replace the trailing slash with .md.)', '\n' + f'- [All features]({SITE}/features/): Every feature, grouped by what it does.\n' + ''.join(f"- [{p['name']}]({SITE}/features/{p['slug']}/): {p['desc']}\n" for p in ordered()) + '\n', '## Core capabilities')
assert len(BY) == len(PAGES) and all(r in BY for p in PAGES for r in p['rel'])
for p in PAGES:
    for b, _ in p['blog']: assert (ROOT / 'blog' / f'{b}.html').exists(), b
    for x in ('title', 'desc'): 
        if len(p[x]) > (60 if x == 'title' else 160): print('long', x, p['slug'], len(p[x]))
print(len(PAGES), 'pages')
