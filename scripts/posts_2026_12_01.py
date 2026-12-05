#!/usr/bin/env python3
"""The return window guide published 2026-12-01."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from post_from_template import make  # noqa: E402

SLUG = 'shopify-return-window-days-left-order-page'
TITLE = 'Show how many days are left to return on the Shopify order page'
DESC = ("Customers ask whether they can still return an order. A Return window block on the Order status page "
        "counts the days from delivery, lists final-sale items and links to your returns page, on Shopify Basic and up.")
OG_ALT = 'Guide: a return window with days left on the Shopify order page'

BODY = '''
<p>After Black Friday the questions change. "Where is my parcel?" turns into "Can I still send this back?", and the answer is usually on a policy page the customer has to find and then count the days for themselves.</p>
<p>The <strong>Return window</strong> block in Smart Checkout Widgets puts the answer on the order's own page in the customer account: how many days are left, which items can't come back, and a link to start the return.</p>
<h2>What the customer sees</h2>
<p>The block changes with the order:</p>
<ul>
  <li><strong>Not shipped yet:</strong> "You will have 30 days to return items once your order arrives."</li>
  <li><strong>Delivered:</strong> "You can return items until December 31 (12 days left)."</li>
  <li><strong>Window closed:</strong> "Returns for this order closed on December 31."</li>
</ul>
<p>Under that it lists any final-sale items in the order, and your returns link while the window is open.</p>
<h2>Where the number of days comes from</h2>
<p>You type it in the block. The app does not read Shopify's return rules, so if you have set a return window there, enter the same number in both places. That also means a holiday policy with a fixed end date, such as "returns until January 31", can't be shown by this block. It counts days from delivery. Put a fixed date in a Custom content block on the Order status page instead.</p>
<h2>When the clock starts</h2>
<p>The count starts when the last package is delivered, as reported by the carrier. If no carrier reported a delivery, it starts when the last package shipped. That can close the window a day or two early, but never later than you promised.</p>
<p>A split order counts as delivered only when every package has arrived. Until every package has shipped, the block shows how many days the customer will get, not a date.</p>
<h2>Final-sale items</h2>
<p>Give your final-sale products a tag (the default is <code>final-sale</code>) and the block lists them by name as not returnable. Customers find out before they pack a parcel, not after it reaches you. Leave the tag empty if you don't sell anything final-sale.</p>
<h2>Starting the return</h2>
<p>The block tells customers how long they have. It doesn't start a return itself. Customers who see "12 days left" will look for a button next to it, so give them one:</p>
<ul>
  <li>If you use a returns app or portal, paste its address in <strong>Returns link</strong> and set the text, such as <em>Start a return</em>. The link shows while the window is open and disappears once it closes.</li>
  <li>If you use Shopify's self-serve returns, Shopify adds its own return request button to the order page. Leave the link empty so the customer doesn't see two.</li>
  <li>If you handle returns by email, link to your returns policy page or a contact page.</li>
</ul>
<h2>Gifts</h2>
<p>The block only shows to the customer who placed the order, signed in to their account. Someone who received the order as a gift never sees it. In December that matters, because many returns are gifts. Print your return terms on the packing slip or in the gift note too, and make sure your returns page works for someone who doesn't have the order number.</p>
<h2>Adding it</h2>
<ol>
  <li>In Smart Checkout Widgets, go to Widgets, then Create widget, and pick <em>Return window</em> under Customer accounts.</li>
  <li>Set the heading, the number of days, your final-sale tag and the returns link, then save.</li>
  <li>In Shopify, go to Settings, then Checkout, then Customize, and switch to the Order status page.</li>
  <li>Click Add block, pick <em>Account blocks</em>, and save the editor.</li>
</ol>
<p>Audience rules work here like on the other account blocks, so you can give VIP customers a longer window: make two Return window blocks, one for customers with your VIP tag and one for customers without it.</p>
<p>The Return window is part of the Growth, Advanced and Pro plans and works on Shopify Basic and up with the new customer accounts. For the rest of the account pages, see <a href="/blog/customize-shopify-customer-account-pages/">how to customize Shopify customer account pages</a> and <a href="/blog/shopify-customer-account-reorder-and-help/">Reorder and Get help buttons</a>.</p>
'''

FAQS = [
    ('Does the Return window read Shopify\'s return rules?',
     'No. You type the number of days in the block. If you also set return rules in Shopify, use the same number in both.'),
    ('When does the return window start?',
     'When the last package is delivered. If no carrier reported a delivery, it starts when the last package shipped.'),
    ('Does it let customers start a return?',
     "Not by itself. Add a returns link to your portal or policy page and it shows while the window is open. If you use Shopify's self-serve returns, Shopify shows its own return request button on the same page."),
    ('Can a gift recipient see it?',
     'No. Only the signed-in customer who placed the order sees it. Put your return terms on the packing slip or gift note for gift orders.'),
    ('Does it need Shopify Plus?',
     'No. It works on Shopify Basic and up with the new customer accounts, on the Growth, Advanced and Pro app plans.'),
]

CTAS = [
    '<a class="btn btn-primary" href="https://apps.shopify.com/smart-checkout-widgets" target="_blank" rel="noopener noreferrer">Install on Shopify</a>',
    '<a class="btn btn-secondary" href="/docs/#account-return-window">Return window docs</a>',
]

if __name__ == '__main__':
    out = make(SLUG, TITLE, DESC, 'customer accounts', SLUG, OG_ALT, '2026-12-01', 'Published December 1, 2026',
               BODY, FAQS, CTAS)
    s = out.read_text()
    # the template's share image has been renamed since make() was written
    s = s.replace('/images/og/hide-cash-on-delivery-shopify-checkout.webp', f'/images/og/{SLUG}.webp')
    s = s.replace('Checkout payment step with Cash on Delivery hidden by a rule for carts over $500', OG_ALT)
    out.write_text(s)
    print('Wrote', out.relative_to(Path(__file__).resolve().parents[1]))
