"""Mock store screens for the feature page walkthroughs. See assets/js/features.js for the data-* rules."""
def P(n): return f'/images/features/p-{n}.webp'
def img(n, cls=''): return f'<img src="{P(n)}" alt="" width="320" height="320" loading="lazy" decoding="async"{f" class={cls}" if cls else ""}>'
def row(l, r='', a=''): return f'<div class="u-row" {a}><span>{l}</span><span>{r}</span></div>'
def line(p, name, sub='', price='', a='', extra=''): return f'<div class="u-line" {a}>{img(p)}<div><strong>{name}</strong><span class="u-m">{sub}</span>{extra}</div><b>{price}</b></div>'
def opt(l, r='', a='', sq=False): return f'<div class="u-opt" {a}><i{" class=sq" if sq else ""}></i><span>{l}</span><b>{r}</b></div>'
def lst(*x): return '<div class="u-list">' + ''.join(x) + '</div>'
def fx(show, html): return f'<div class="u-fx" data-show="{show}"><div>{html}</div></div>'
def app(html, a='', w=False): return f'<div class="u-app{" u-app--w" if w else ""}" {a}>{html}</div>'
def field(l, v='', a=''): return f'<div class="u-field" {a}><small>{l}</small><span>{v}</span></div>'
def btn(l, a='', c=''): return f'<span class="u-btn {c}" {a}>{l}</span>'
def h(t): return f'<p class="u-h">{t}</p>'
def m(t, a=''): return f'<p class="u-m" {a}>{t}</p>'
def tag(t, c='', a=''): return f'<span class="u-tag {c}" {a}>{t}</span>'
def sec(t, html): return f'<div class="u-stack">{h(t)}{html}</div>'
def tot(*rows): return '<div class="u-tot">' + ''.join(row(*r) for r in rows) + '</div>'
def t(rule): return f'<span data-txt="{rule}">{rule.split("|")[0].split(":",1)[1]}</span>'
def two(a, b): return f'<div class="u-2">{a}{b}</div>'
def cols(main, side): return f'<div class="u u-cols"><div class="u-main">{main}</div><div class="u-side">{side}</div></div>'
BRAND = '<div class="u-brand">Your store<small>{}</small></div>'
def checkout(main, side): return ('yourstore.com/checkout', cols(BRAND.format('Checkout') + main, side))
def thanks(main, side=None, word='Thank you, Ana!'):
    return ('yourstore.com/thank-you', cols(BRAND.format('Order #1051') + f'<div class="u-ok"><i>✓</i><div>{h(word)}{m("Your order is confirmed")}</div></div>' + main, side or SIDE))
def status(main, side=None):
    return ('account.yourstore.com/orders/1051', cols(BRAND.format('Order #1051') + main, side or SIDE))
def nav(active): return '<div class="u-nav"><strong>Your store</strong>' + ''.join(f'<span{" class=is-on" if x==active else ""}>{x}</span>' for x in ('Shop', 'Orders', 'Profile')) + '</div>'
def account(active, body): return (f'account.yourstore.com/{active.lower()}', f'<div class="u u-page">{nav(active)}<div class="u-main" style="background:none">{body}</div></div>')
def product(p, name, price, body): return ('yourstore.com/products/' + p, cols(img(p, 'u-hero'), f'<p class="u-h" style="font-size:18px">{name}</p><p>{price}</p>{body}').replace('class="u-side"', 'class="u-side" style="background:#fff;border:0"'))
def cart(body): return ('yourstore.com/cart', f'<div class="u"><div class="u-main" style="max-width:520px;margin:auto"><div class="u-brand">Your cart</div>{body}</div></div>')
CANDLE = line('candle', 'Amber candle', '220 g', '$24.00'); MUG = line('mug', 'Stoneware mug', 'Oat', '$28.00'); TOTE = line('tote', 'Linen tote', 'Natural', '$34.00')
SWEATER = line('sweater', 'Rib sweater', 'Lilac, M', '$74.00')
SIDE = CANDLE + MUG + tot(('Subtotal', '$52.00'), ('Shipping', '$6.00'), ('Total', '$58.00'))
CARD = lst(opt('Credit card', a='data-on="0+"'), opt('PayPal'))
CONTACT = sec('Contact', field('Email', 'ana@example.com'))
SHIP = sec('Delivery', field('Address', '14 Orchard Lane'))
def card(html, a=''): return f'<div class="u-card" {a}>{html}</div>'
def bars(*rows): return '<div class="u-bars">' + ''.join(f'<div><div class="u-row"><span>{l}</span><b>{v}</b></div><div class="u-bar"><i data-w="{w}"></i></div></div>' for l, v, w in rows) + '</div>'
