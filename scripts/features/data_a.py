from ui import *
PAGES = []
def page(slug, group, name, **k): PAGES.append(dict(slug=slug, group=group, name=name, **k))
BASIC, PLUS = 'Shopify Basic and up', 'Shopify Plus'
ANY, GROW, PRO = 'Every app plan, including free', 'Growth, Advanced and Pro', 'Pro'

page('payment-rules', 'rules', 'Payment rules', sp=BASIC, ap=ANY, on=['Checkout'], docs='payment-rules',
 h1='Show the right way to pay, <em>hide the rest</em>.', title='Hide Cash on Delivery and Payment Methods in Shopify',
 desc='Hide, rename or reorder payment methods in Shopify checkout by cart total, country, customer or product. Works on Shopify Basic and up, free to start.',
 card='Hide, rename or reorder payment methods by order, place or customer.',
 sub='Cash on Delivery for a $900 parcel abroad is a refund waiting to happen. Set one rule and it only appears where you want it.',
 what='Payment rules hide, rename or reorder the payment methods in your Shopify checkout when an order meets conditions you choose, such as cart total, country, product or customer tag. They run as a Shopify Function, so there is no theme code and no Shopify Plus requirement.',
 setup='One minute from a template',
 demo=[('A small order', 'At $30, every payment method you accept is on offer.'), ('The cart passes $500', 'That is the limit you set in the rule.'), ('Cash on Delivery is gone', 'The shopper pays up front. Nothing looks broken or greyed out.'), ('Clearer names', 'A second rule renames bank transfer for business customers.')],
 scene=lambda: checkout(CONTACT + sec('Payment', lst(opt('Credit card', a='data-on="0+"'), opt('PayPal'), fx('0-1', opt('Cash on Delivery', 'Pay at the door', 'data-hl="0"')), opt(t('0:Bank transfer|3:Pay by invoice, 30 days'), a='data-hl="3"'))) + btn('Pay now'),
   CANDLE + fx('1+', line('sweater', 'Rib sweater', '× 7', '$518.00')) + tot(('Subtotal', t('0:$24.00|1:$542.00')), ('Shipping', '$6.00'), ('Total', t('0:$30.00|1:$548.00'), 'data-hl="1"')) + fx('2', app(tag('Rule') + '<span>Total over $500: hide Cash on Delivery</span>', 'data-hl="2"'))),
 can=[('Hide', 'Take a method off the list for orders, places or customers where it costs you money.'), ('Rename', 'Turn “Cash on Delivery (COD)” into “Pay in cash when your order arrives”.'), ('Reorder', 'Put the cheapest or safest method first.'), ('Combine conditions', 'Match any, all or none of them: cart total, weight, quantity, product tag, collection, customer tag, country, postcode, weekday or date.')],
 uses=[('COD parcels refused at the door', 'Hide Cash on Delivery above an order total'), ('Cash you cannot collect abroad', 'Offer Cash on Delivery only in your own country'), ('Wholesale customers on invoice', 'Hide invoice payment unless the customer has your wholesale tag')],
 steps=['Open Payment Customizations in the app, or pick a template on the home page.', 'Type the payment method name and set your conditions.', 'Save. The rule is live at checkout straight away.'],
 know=['Shopify limits some methods for every app. Below Plus, stores in the US and Canada cannot change credit card payments. Wallets such as Shop Pay and Apple Pay can be hidden, but not renamed or reordered.', 'Customer conditions such as tags only match signed-in customers.', 'Methods match by name, so a rule on “Cash” catches every method with that word in it.'],
 faq=[('How do I hide Cash on Delivery in Shopify checkout?', 'Open the “Hide Cash on Delivery on large orders” template in Smart Checkout Widgets, set your limit and save. You can hide it by order total, country, postcode, product or customer instead.'), ('Can I hide a payment method for one country?', 'Yes. Use the country condition, with several country codes separated by commas if you need more than one.'), ('Can I show a payment method only to some customers?', 'Yes. Hide it unless the customer has a tag, has ordered before or has spent a certain amount.')],
 blog=[('hide-cash-on-delivery-shopify-checkout', 'How to hide Cash on Delivery'), ('reduce-cod-rto-shopify-india', 'Cutting COD returns in India')], rel=['shipping-rules', 'payment-icons', 'consent-check'])

page('shipping-rules', 'rules', 'Shipping rules', sp=BASIC, ap=ANY, on=['Checkout'], docs='shipping-rules',
 h1='Shipping rates that <em>explain themselves</em>.', title='Hide, Rename and Reorder Shipping Methods in Shopify',
 desc='Rename shipping rates with delivery times, hide couriers that do not fit the order and show only the right rates by postcode. Shopify Basic and up.',
 card='Rename rates with delivery times, hide the wrong couriers, sort by postcode.',
 sub='“Standard” tells nobody when the parcel lands. Rename rates, hide couriers that cannot deliver, and put the best option first.',
 what='Shipping rules rename, hide or reorder the delivery options in your Shopify checkout, or show only the ones you name, based on the cart, customer, address or date. They change rates Shopify already offers. They work on Shopify Basic and up and inside each package of a split shipment.',
 setup='One minute from a template',
 demo=[('Vague rate names', 'Shoppers guess which rate arrives in time.'), ('Names with delivery times', 'A rename rule adds the days to each rate.'), ('A rural postcode', 'The shopper types 4870, where your express courier does not go.'), ('Only the right couriers', 'Express disappears and the rural courier moves to the top.')],
 scene=lambda: checkout(sec('Delivery', field('Address', '14 Orchard Lane') + two(field('City', 'Cairns'), field('Postcode', '<span data-type="2:4870"></span>', 'data-cur="2" data-hl="2"'))) + sec('Shipping method', lst(fx('3+', opt('Rural courier · 4–6 days', '$9.00', 'data-on="3+" data-hl="3"')), opt(t('0:Standard|1:Standard · 3–5 days'), '$6.00', 'data-on="0-2" data-hl="1"'), fx('0-2', opt(t('0:Express|1:Express · tomorrow by noon'), '$14.00')), opt('Click and collect', 'Free'))) + btn('Continue to payment'),
   CANDLE + MUG + tot(('Subtotal', '$52.00'), ('Shipping', t('0:$6.00|3:$9.00')), ('Total', t('0:$58.00|3:$61.00')))),
 can=[('Rename', 'Add delivery times, cutoffs or plain words. Schedule a new name for a date, such as a holiday cutoff.'), ('Hide', 'Remove a rate for heavy orders, oversized products, weekends or places it cannot reach.'), ('Show only', 'Name the rates to keep and hide everything else for matching buyers.'), ('Aim precisely', 'Limit a rule to shipping rates, local delivery, pickup points, pickup locations or retail.')],
 uses=[('“Where is my order?” emails', 'Rename rates with a delivery time'), ('A courier that skips some areas', 'Show only your rural rate for postcodes 4800-4899'), ('Express sold on a Friday night', 'Hide express shipping at weekends')],
 steps=['Open Shipping Customizations in the app, or pick a template.', 'Type the rate name, the change and your conditions.', 'Save. The rule runs at your next checkout.'],
 know=['Rules cannot change a rate’s price. For a surcharge, create a rate in Shopify and use rules to decide who sees it.', 'Shopify keeps the carrier’s name in front of renamed carrier rates.', 'Shopify lets apps hide individual pickup locations, not the Pick up option itself.'],
 faq=[('Can I hide a shipping method by postcode in Shopify?', 'Yes. Use the ZIP / postal code condition with exact codes or numeric ranges such as 2000-2999. Letter-based codes, as in the UK and Canada, use “starts with”.'), ('Can I rename a Shopify shipping rate?', 'Yes. Flat rates show exactly what you type. Rates from a carrier keep the carrier name in front.'), ('Do rules work with split shipping?', 'Yes. Rules apply inside each shipment, and a show-only rule never leaves a package without a rate.')],
 blog=[('hide-rename-reorder-shipping-methods-shopify-checkout', 'Shipping rules guide'), ('shopify-shipping-rates-by-postcode', 'Rates by postcode')], rel=['payment-rules', 'delivery-dates', 'custom-banner'])

def cal(extra=lambda d: ''):
    out = '<div class="u-cal">' + ''.join(f'<b>{d}</b>' for d in ('Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su'))
    for d in range(14, 28): out += f'<span {extra(d)}>{d}</span>'
    return out + '</div>'
def _dd(d):
    if d in (14, 15, 20, 25, 26, 27): return 'class="x"'
    return 'data-cur="1" data-on="1+"' if d == 18 else ''
page('delivery-dates', 'delivery', 'Delivery dates', sp=BASIC, ap=GROW, on=['Product page', 'Cart', 'Checkout', 'Thank you', 'Order status'], docs='delivery-dates',
 h1='Let shoppers <em>pick the day</em> it arrives.', title='Shopify Delivery Date Picker for Product Page and Cart',
 desc='Add a delivery and pickup calendar to your Shopify product pages and cart, with lead times, cutoffs, closed days and time windows. Shopify Basic and up.',
 card='A calendar on the product page and in the cart, with time windows.',
 sub='Flowers for Friday. Cake for the party. A sofa when someone is home. Add a calendar to your product page and cart, and get the date on every order.',
 what='Delivery dates adds a calendar to your Shopify product pages, cart and cart drawer, where shoppers choose shipping, local delivery or pickup, then a date and, if you offer them, a time window. You set lead days, cutoff times and closed dates, and can refuse checkout without a date.',
 setup='About ten minutes, no code',
 demo=[('Choose how to get it', 'Shipping, local delivery or pickup, each with its own rules.'), ('Pick a day', 'Past days, closed days and days inside your lead time cannot be picked.'), ('Pick a time', 'Morning or afternoon, from the windows you set for that day.'), ('It is on the order', 'You see it in Shopify. The customer sees it on the Thank you page.')],
 scene=lambda: product('bouquet', 'Peony bouquet', '$58.00', app(h('When would you like it?') + '<div class="u-chips"><span class="u-chip" data-on="9">Shipping</span><span class="u-chip" data-cur="0" data-on="0+">Local delivery</span><span class="u-chip">Pickup</span></div>' + '<div class="u-row"><b>December 2026</b></div>' + cal(_dd) + fx('1+', '<div class="u-chips"><span class="u-chip">Morning 9–12</span><span class="u-chip" data-cur="2" data-on="2+">Afternoon 2–5</span></div>') + fx('3', '<div class="u-ok" data-hl="3"><i>✓</i><div><b>Friday 18 December</b>' + m('Local delivery, 2–5 pm. Saved on the order.') + '</div></div>'), w=True) + btn('Add to cart')),
 can=[('Calendar rules', 'Lead days, a daily cutoff, weekdays and up to 100 closed dates or ranges, with bookings up to a year ahead.'), ('Time windows', 'Up to 12 named windows per method, each on the weekdays you choose.'), ('A date on every order', 'Switch on the check and checkout refuses physical orders with no date, or a date you no longer offer.'), ('A plan for each day', 'The Deliveries page lists each day’s orders and a pick list you can print or export.')],
 uses=[('Florists', 'Same-day local delivery until a 1 pm cutoff'), ('Bakeries', 'Two lead days, with pickup windows on Saturday'), ('Furniture', 'Weekday deliveries in morning or afternoon slots')],
 steps=['Switch the calendar on under Delivery Dates and choose the delivery methods.', 'Click “Switch on in theme” and save your theme.', 'Add the Delivery date block to the Thank you and Order status pages.'],
 know=['One date covers the whole cart.', 'All pickup locations share the same days, lead time and cutoff.', 'With a required date, checkout links and draft orders are checked too, though staff can create a draft order anyway. Point of sale is not checked.'],
 faq=[('Can customers choose a delivery date on Shopify?', 'Not natively: Shopify shows estimates. Smart Checkout Widgets adds a calendar to product pages, the cart page and the cart drawer, and saves the choice on the order.'), ('Can I make the delivery date required?', 'Yes. Switch on “Require a date before checkout”. It is off by default and never asks for a date on digital products.'), ('Can I sort Shopify orders by delivery date?', 'The Deliveries page in the app groups orders by date. You can also tag orders with the date and filter by tag in Shopify.')],
 blog=[('shopify-delivery-date-picker', 'Delivery date picker guide'), ('shopify-delivery-pickup-dates-florists-bakeries', 'For florists and bakeries')], rel=['delivery-capacity', 'shipping-rules', 'order-editing'])

def _dc(d):
    if d in (14, 15, 16, 20, 25, 26, 27): return 'class="x"'
    return {17: 'data-cls="is-full:1+" data-hl="1"', 18: 'data-cur="2" data-on="2+"'}.get(d, '')
page('delivery-capacity', 'delivery', 'Delivery capacity', sp=BASIC, ap=GROW, on=['Product page', 'Cart', 'Checkout'], docs='delivery-capacity',
 h1='Sell out a day, <em>never oversell it</em>.', title='Daily Order Limits for Shopify Delivery Dates',
 desc='Set how many orders or items you can deliver each day. Full dates close themselves in the calendar, and a picked date is held while the shopper pays.',
 card='Daily limits that close full dates and hold a picked one.',
 sub='Your oven makes 288 cookies a day. Set that number once, and the calendar stops offering days that cannot take another box.',
 what='Delivery capacity puts a daily limit on your Shopify delivery calendar, counted in orders or in units per product. A date is offered only when it has room for the whole cart. Choosing one holds the space for a set time, and checkout refuses an order the day cannot fit.',
 setup='Five minutes once Delivery dates is on',
 demo=[('A big cart', 'Four boxes of six. That is 24 cookies to bake.'), ('Thursday is nearly full', 'Only 12 places left, so the calendar closes it for this cart.'), ('Friday has room', 'Picking it holds 24 places while the shopper checks out.'), ('Booked', 'The order takes its places. Nobody else can.')],
 scene=lambda: product('cookies', 'Cookie box of 6', '$18.00 each · 4 in cart', app(h('Choose your pickup day') + '<b>December 2026</b>' + cal(_dc) + fx('1', m('Thursday 17: 12 places left, your cart needs 24')) + fx('2', '<div class="u-row" data-hl="2"><span>Friday 18 December</span>' + tag('Held 29:59') + '</div>') + fx('3', '<div class="u-ok"><i>✓</i><div><b>Booked for Friday</b>' + m('24 of 288 places taken by this order') + '</div></div>'), w=True) + app('<div class="u-row"><b>Friday’s places</b>' + t('0:180 of 288 taken|2:180 taken, 24 held|3:204 of 288 taken') + '</div><div class="u-bar"><i data-w="0:62 3:71"></i></div>', 'data-hl="3"')),
 can=[('Count your way', 'Limit orders, or give each variant a number so a box of 12 counts as 12.'), ('Limit each method', 'Give shipping, local delivery and pickup their own daily limits, with or without one for the whole day.'), ('Change one date', 'Override the limit for a holiday, or close a day for shipping while pickup stays open.'), ('Reserve places', 'Set units aside for an event, with a note, before customers can book them.'), ('Hold while they pay', 'A chosen date is held for the time you set, so two shoppers cannot take the last place.')],
 uses=[('Bakeries', 'Limit the items baked per day'), ('One delivery van', 'Allow 20 van deliveries and 50 pickups a day'), ('A catering job on Saturday', 'Reserve 100 units on that date')],
 steps=['Switch on Delivery Dates.', 'Open Daily capacity and set your limit and units per item.', 'Allow the checkout check, then switch capacity on.'],
 know=['Switching capacity on also makes a date required at checkout.', 'Buy it now and express buttons on product pages skip the cart, so checkout sends those shoppers back to pick a date.', 'Draft orders are checked too. Staff see a warning and can create the order anyway, but a customer paying by link is stopped unless you turn the checkout rules off for that link.', 'Point of sale is not checked.'],
 faq=[('Can I limit the number of orders per day on Shopify?', 'Yes, by delivery or pickup date. Set a daily limit in orders or units, and full dates close themselves in the calendar.'), ('Can delivery and pickup have different limits?', 'Yes. Set a limit for shipping, local delivery or pickup, for example 20 van deliveries and 50 pickups. When one is full, the others stay open. Time windows do not have their own limits.'), ('What if two customers want the last slot?', 'The first to pick the date holds it for the time you set. The second is told it just filled up.'), ('Does changing the limit affect existing orders?', 'No. If a date already has more than the new limit, it is marked over and takes no new bookings.')],
 blog=[('shopify-delivery-pickup-dates-florists-bakeries', 'Dates for florists and bakeries')], rel=['delivery-dates', 'shipping-rules', 'line-item-fields'])

page('free-gifts', 'grow', 'Free gifts', sp=BASIC, ap=ANY, on=['Cart', 'Checkout'], docs='gifts',
 h1='The gift lands in the cart <em>by itself</em>.', title='Automatic Free Gift with Purchase for Shopify',
 desc='Add a free gift to the Shopify cart automatically when it reaches a spend or item minimum, and remove it when it does not. Shopify Basic and up.',
 card='Adds the gift when the cart qualifies, removes it when it does not.',
 sub='Spend $60, get a free tin. No code to type, no “add the gift yourself” instructions, no gift left in a cart that stopped qualifying.',
 what='Free gifts adds a product to the Shopify cart at no charge once the cart reaches the amount or item count you set, and takes it out again if the cart drops below. It uses a Shopify discount and a theme app embed, so it works on Shopify Basic and up without code.',
 setup='Five minutes',
 demo=[('Close to the minimum', 'The cart holds $52 and the gift starts at $60.'), ('One more item', 'A second candle takes the cart to $76.'), ('The gift appears', 'The tin is added and discounted to free.'), ('Changed their mind', 'Remove the candle and the gift goes too.')],
 scene=lambda: cart(CANDLE + MUG + fx('1-2', line('candle', 'Amber candle', 'Second one', '$24.00')) + fx('2', app(line('tin', 'Violet tea tin', tag('Free gift'), '<s class="u-m">$14</s> $0.00'), 'data-hl="2"')) + tot(('Total', t('0:$52.00|1:$76.00|3:$52.00'))) + '<span class="u-row"><span class="u-btn u-btn--s u-btn--o" data-cur="3">Remove candle</span><span class="u-btn u-btn--s u-btn--o" data-cur="1">Add a candle</span></span>' + btn('Check out')),
 can=[('Spend or item minimum', 'Count the whole cart, some products or a collection.'), ('Tiers', 'Run several gifts at different amounts. A gift shared by two tiers is given once.'), ('Protect your margin', 'Stop discount codes while an automatic gift is in the cart, with your own message.'), ('Chosen customers', 'On paid plans, limit a gift to customers or segments.')],
 uses=[('Average order stuck below a target', 'Gift at a little above your average order'), ('Stock that will not sell', 'Give it away at a spend threshold'), ('A VIP week', 'Gift for one customer segment, with dates')],
 steps=['Create an automatic gift under Checkout Gifts and set the minimum.', 'Switch on Smart Gifts in the cart in your theme’s app embeds.', 'Add products until the cart qualifies and check the gift appears.'],
 know=['Give gift products a normal price. The app discounts them to zero.', 'Buy it now and express buttons skip the cart, so gifts on those orders need Shopify Plus.', 'Gift codes and letting shoppers choose are Plus features.', 'The app does not swap in another product when a gift sells out. You choose the replacement.'],
 faq=[('How do I add a free gift to a Shopify cart automatically?', 'Create an automatic gift with a minimum in Smart Checkout Widgets and switch on its theme app embed. The gift is added when the cart qualifies.'), ('Does Shopify add the free item for buy X get Y?', 'No. Shopify applies the discount only if the shopper adds the item. This app adds it for them.'), ('What happens if the cart drops below the minimum?', 'The gift is removed from the cart.'), ('What happens when the free gift sells out?', 'It stops being added, and comes out of carts that already hold it. Other gifts in the offer are still given. This needs inventory tracking on, and “Continue selling when out of stock” off, for the gift in Shopify.')],
 blog=[('automatic-shopify-checkout-gifts', 'Automatic gifts guide'), ('free-gift-slow-moving-stock-shopify', 'Gifts from slow stock')], rel=['gift-choice', 'progress-bar', 'upsells'])

page('gift-choice', 'grow', 'Gift choice and gift codes', sp=PLUS, ap=ANY, on=['Checkout'], docs='customer-choice-gifts',
 h1='Let them <em>choose</em> their gift.', title='Let Customers Choose a Free Gift in Shopify Checkout',
 desc='Offer several free gifts in Shopify Plus checkout and let customers pick, with a cap on how many. Unlock gifts with a discount code too.',
 card='Several gifts in checkout, a cap on how many they take.',
 sub='A gift nobody wanted is just postage. Show a few, let the shopper pick, and cap how many they take.',
 what='Gift choice shows several free products inside Shopify Plus checkout and lets the customer pick the one they want, up to a limit you set. Gifts can unlock at a spend minimum or with a discount code, and come out of the order if the code is removed.',
 setup='Ten minutes',
 demo=[('The order qualifies', 'A spend minimum or a discount code unlocks the gifts.'), ('Three to choose from', 'Shown in the order summary, right where the total is.'), ('One tap', 'The shopper picks the mug.'), ('Added free', 'The gift joins the order at $0.')],
 scene=lambda: checkout(CONTACT + SHIP + sec('Payment', CARD) + btn('Pay now'),
   line('sweater', 'Rib sweater', 'Lilac, M', '$74.00') + fx('3', line('mug', 'Stoneware mug', tag('Free gift'), '$0.00')) + fx('1+', app(h('Pick your free gift') + '<div class="u-grid3">' + ''.join(f'<div class="u-tile" {a}>{img(p)}{n}</div>' for p, n, a in (('candle', 'Candle', ''), ('mug', 'Mug', 'data-cur="2" data-on="2+"'), ('tin', 'Tea tin', ''))) + '</div>' + m('Choose 1 of 3'), 'data-hl="1"')) + tot(('Discount', 'GIFTME'), ('Total', '$74.00', 'data-hl="0"'))),
 can=[('Pick 1, or 2 of 6', 'You set the cap, so the cost stays known.'), ('Gift codes', 'Tie the gift to a code for creators, email or packaging inserts.'), ('Your words', 'Edit the message above the gifts and show or hide their prices.'), ('Works with Buy it now', 'The block adds gifts inside checkout, so express orders get them too.')],
 uses=[('Samples with beauty orders', 'Pick 2 of 6 sachets'), ('A creator’s code', 'Code unlocks a choice of gifts'), ('A seasonal thank you', 'Spend minimum with three gifts')],
 steps=['Create a gift with several products under Checkout Gifts.', 'Turn on customer choice and set the cap.', 'Add the Smart Gifts block to the order summary in Shopify’s checkout editor.'],
 know=['Only Shopify Plus stores can add apps to the checkout page, so this needs Plus.', 'One gift code works per order unless you allow several.', 'Give gift products a normal price so the discount can be removed cleanly.', 'Sold-out gifts are left out of the list, so shoppers pick from what is in stock.'],
 faq=[('Can customers choose their free gift in Shopify?', 'On Shopify Plus, yes. Smart Checkout Widgets shows the gifts in checkout and caps how many each shopper takes.'), ('Can a discount code add a free gift?', 'Yes. On Plus the gift is added when the code is applied and removed with it.'), ('What can stores below Plus do?', 'They can give automatic gifts in the cart on Shopify Basic and up.')],
 blog=[('customer-choice-free-gift-shopify-checkout', 'Why choice works'), ('shopify-bogo-discount-code', 'BOGO codes guide')], rel=['free-gifts', 'upsells', 'custom-banner'])

page('upsells', 'grow', 'Upsells', sp=BASIC, ap='Every app plan, including free; Growth and up on account pages', on=['Product page', 'Cart', 'Checkout', 'Thank you', 'Order status', 'Account'], docs='upsells',
 h1='When the cart has this, <em>offer that</em>.', title='Shopify Upsell Rules for Cart, Product Page and Checkout',
 desc='Write upsells as rules: when the cart has X, offer Y at its own discount. Cart drawer and product pages on Shopify Basic and up, checkout on Plus.',
 card='Rule-based offers in the cart, on product pages and in checkout.',
 sub='A mug with the candle, at $4 off, only when there is a candle in the cart. Relevant offers, one tap to add.',
 what='Upsells offer extra products that match what is in the Shopify cart. Rules say “when the cart has this, offer that” by product, collection, tag or total, each with its own discount. Offers show in the cart, on product pages and in a popup on Shopify Basic and up, and inside checkout on Plus.',
 setup='Ten minutes',
 demo=[('A candle in the cart', 'Your rule watches for it.'), ('The matching offer', 'A mug, $4 off, with the reason in the headline.'), ('One tap', 'Added without leaving the cart.'), ('Next offer, or none', 'The list moves on. Products already in the cart are never offered.')],
 scene=lambda: cart(line('candle', 'Amber candle', '220 g', '$24.00', 'data-hl="0"') + fx('2+', line('mug', 'Stoneware mug', tag('Offer applied'), '<s class="u-m">$28</s> $24.00')) + app(h(t('0:Goes well with your candle|3:Carry it all home')) + fx('0-2', line('mug', 'Stoneware mug', 'Save $4 today', '<span class="u-btn u-btn--s u-btn--v" data-cur="2" data-txt="0:Add|2:Added ✓">Add</span>')) + fx('3', line('tote', 'Linen tote', '10% off', '<span class="u-btn u-btn--s u-btn--v">Add</span>')), 'data-hl="1 3"') + tot(('Total', t('0:$24.00|2:$48.00'))) + btn('Check out')),
 can=[('Rules, not guesses', 'Match products, collections, tags or cart total, with any or all conditions.'), ('A discount per offer', 'Full price, an amount off or a percent off, shown against the normal price.'), ('Everywhere they shop', 'Cart drawer, cart page, product page as list, grid or slider, add-to-cart popup and exit intent.'), ('Big catalogues', 'Import and export rules as CSV, and test a cart before you go live.')],
 uses=[('Accessories', 'Cart has a camera, offer the case'), ('Refills', 'Cart has a dispenser, offer two refills at 15% off'), ('Below free shipping', 'Cart under $50, offer something small')],
 steps=['Create an Upsell widget and pick products, or switch to Rules.', 'Switch on “Cart progress and upsells” in your theme’s app embeds.', 'On Plus, add the Upsell block in the checkout editor too.'],
 know=['Show from and Show until dates start and end an offer on their own.', 'On Thank you and Order status pages an offer opens a new cart at the normal price.', 'An order discount that does not combine with product discounts can cancel the offer’s price.', 'Adding inside checkout needs Shopify Plus.'],
 faq=[('Can I upsell in the Shopify cart without Plus?', 'Yes. The Upsell widget shows in the cart drawer, on the cart page, on product pages and in a popup on Shopify Basic and up.'), ('Can each upsell have its own discount?', 'Yes. Every rule can have a percent or amount off, applied by one automatic discount the app creates.'), ('Will it offer sold-out products?', 'On your online store, never. In checkout you can choose to hide them.')],
 blog=[('shopify-checkout-upsell-rules', 'Upsell rules guide'), ('best-shopify-checkout-upsell-apps-2027', 'Upsell apps compared')], rel=['thank-you-offers', 'progress-bar', 'free-gifts'])

page('thank-you-offers', 'after', 'Post-purchase offers', sp=BASIC, ap=PRO, on=['Thank you'], docs='widgets',
 h1='They just said yes. <em>Ask once more.</em>', title='Shopify Post-Purchase Offer on the Thank You Page',
 desc='Show one discounted product after payment on the Shopify Thank you page. Pick who sees it by order total or product. Shopify Basic and up, Pro plan.',
 card='One discounted product, offered right after payment.',
 sub='The moment after payment is the calmest in the whole purchase. Show one good product at a price they only get here.',
 what='A post-purchase offer shows one product on the Shopify Thank you page, after the order is paid, at a special price. One tap opens checkout with the product and discount already applied, as a new order. You choose which orders see it, by total or by product.',
 setup='Five minutes',
 demo=[('The order is paid', 'Nothing here can get in the way of the sale you just made.'), ('One offer', 'A matching tea tin, 15% off, only on this page.'), ('One tap', 'Checkout opens with the discount already applied.'), ('A second order', 'The shopper reviews and pays as usual.')],
 scene=lambda: thanks(fx('1+', app(h('A thank-you price, just for you') + line('tin', 'Violet tea tin', tag('15% off', 'u-tag--g'), '<s class="u-m">$14</s> $11.90') + btn(t('0:Get this offer|3:Discount applied ✓'), 'data-cur="2"', 'u-btn--v'), 'data-hl="1"')) + m('We’ll email you when your order ships.'),
   CANDLE + MUG + tot(('Paid', '$58.00', 'data-hl="0"')) + fx('2+', app(h('New checkout') + line('tin', 'Violet tea tin', 'THANKYOU code applied', '$11.90') + btn('Pay now', 'data-hl="3"'), w=True))),
 can=[('Pick the orders', 'Only orders above an amount, or with certain products.'), ('Set the price', 'Percent off, amount off or no discount, with your own label.'), ('Pick the variants', 'Choose which sizes or colours shoppers can take.'), ('Keep it relevant', 'A product already in the order is never offered.')],
 uses=[('Consumables', 'A refill at 15% off'), ('Gift buyers', 'The same candle, for yourself'), ('Large orders', 'A premium product above a set total')],
 steps=['Create a Post-purchase offer widget and choose the product and discount.', 'Open the Thank you page in Shopify’s checkout editor.', 'Add the Thank you offer block and save.'],
 know=['The offer is a separate order, so the customer pays again and your normal shipping rates apply.', 'A one-click version on Shopify’s own post-purchase page is waiting for Shopify’s approval.'],
 faq=[('Can I add an upsell to the Shopify Thank you page?', 'Yes. This block works on Shopify Basic and up, and offers one product with its own discount.'), ('Does the offer join the original order?', 'No. It opens checkout as a new order with the discount applied.'), ('Can I choose who sees it?', 'Yes. Set a minimum order total, trigger products, or both.')],
 blog=[('shopify-thank-you-page-upgrade-what-to-add', 'What to add to your Thank you page')], rel=['upsells', 'post-purchase-survey', 'thank-you-page'])

page('progress-bar', 'grow', 'Progress bar', sp=BASIC, ap=ANY, on=['Product page', 'Cart', 'Checkout'], docs='online-store',
 h1='Show them how <em>close</em> they are.', title='Free Shipping Progress Bar for Shopify Cart',
 desc='A free shipping progress bar for your Shopify cart drawer, cart page and product pages that updates as shoppers add items. Shopify Basic and up.',
 card='“$18 away from free shipping”, updating as they shop.',
 sub='“$18 away from free shipping” does more than a banner ever will. The bar fills as they add, in the cart and on the product page.',
 what='The Progress bar shows shoppers how far their Shopify cart is from a target such as free shipping, and updates as items are added. It shows in the cart drawer, on the cart page and on product pages on Shopify Basic and up, and in checkout on Shopify Plus.',
 setup='Five minutes',
 demo=[('Just started', 'A $24 cart and a clear goal.'), ('Getting closer', 'The bar moves with every item.'), ('There', 'Your success message takes over.'), ('A reason to finish', 'They head to checkout with the reward in hand.')],
 scene=lambda: cart(app('<b>' + t('0:You’re $36 away from free shipping|1:Only $8 away from free shipping|2:You’ve got free shipping 🎉') + '</b><div class="u-bar"><i data-w="0:40 1:86 2:100"></i></div>', 'data-hl="0-2"') + CANDLE + fx('1+', MUG) + fx('2+', line('tin', 'Violet tea tin', '', '$14.00')) + tot(('Shipping', t('0:$6.00|2:Free')), ('Total', t('0:$24.00|1:$52.00|2:$66.00'))) + btn('Check out', 'data-cur="3"')),
 can=[('Your target', 'Any cart value, with your own messages before and after.'), ('Your look', 'Set the colours. The bar follows your theme’s font and corners.'), ('Only where it applies', 'Show it by product, cart value, or shipping country and state.'), ('No page reloads', 'It updates as the cart changes, in Dawn, Horizon and themes like them.')],
 uses=[('Free shipping at $60', 'Bar in the cart drawer'), ('A gift at $80', 'Pair it with an automatic gift'), ('Free shipping in one country', 'Add a country condition')],
 steps=['Create a Progress bar widget and set the target.', 'Switch on “Cart progress and upsells” in your theme’s app embeds.', 'Optional: add the block to product pages, or to checkout on Plus.'],
 know=['The bar shows progress. Set up the free shipping rate or gift itself in Shopify or under Checkout Gifts.', 'Nothing shows while the cart is empty.'],
 faq=[('How do I add a free shipping bar to Shopify?', 'Create a Progress bar in Smart Checkout Widgets and switch on its theme app embed. It appears at the top of the cart drawer and cart page.'), ('Does it work in the cart drawer?', 'Yes. Dawn, Horizon and themes built like them need no setup. Others can be placed with a CSS selector.'), ('Can it show in checkout?', 'Yes, on Shopify Plus.')],
 blog=[('free-shipping-progress-bar-shopify-checkout', 'Progress bar guide')], rel=['free-gifts', 'upsells', 'shipping-rules'])

page('stock-urgency', 'grow', 'Low-stock badges', sp=PLUS, ap=PRO, on=['Checkout'], docs='stock-urgency',
 h1='“Only 3 left.” <em>And it’s true.</em>', title='Low Stock Badge for Shopify Checkout, Real Inventory',
 desc='Show “Only 3 left” under items in Shopify Plus checkout using real inventory. You set the threshold and message. Never shown on untracked stock.',
 card='“Only 3 left” in checkout, from your real inventory.',
 sub='A quiet nudge for shoppers who are about to leave and think about it. Always your real count, never a made-up one.',
 what='Low-stock badges show a message such as “Only 3 left” under items in Shopify Plus checkout when stock falls to a number you choose. The count is your real Shopify inventory. Items that do not track stock, or keep selling at zero, never show one.',
 setup='Three minutes',
 demo=[('A normal checkout', 'Two items, one of them running low.'), ('The badge', 'Three sweaters left, so the message shows.'), ('Only where true', 'The candle has plenty of stock and stays quiet.'), ('A reason to finish', 'The shopper knows before they pay.')],
 scene=lambda: checkout(CONTACT + SHIP + sec('Payment', CARD) + btn('Pay now', 'data-cur="3"'), line('sweater', 'Rib sweater', 'Lilac, M', '$74.00') + fx('1+', app('<b>⚡ Only 3 left, selling fast!</b>', 'data-hl="1"')) + line('candle', 'Amber candle', '220 g', '$24.00', 'data-hl="2"') + tot(('Shipping', '$6.00'), ('Total', '$104.00'))),
 can=[('Your threshold', 'Show it at 3, 5 or any number.'), ('Your message', 'Write the line, and {{count}} becomes the number left.'), ('Your style', 'Grey or red, with a clock, lightning or alert icon.'), ('Honest by design', 'Gifts, untracked items and items that oversell are skipped.')],
 uses=[('Limited drops', 'Threshold of 10'), ('Sizes selling through', 'Threshold of 3'), ('Seasonal stock', 'Turn it on for the last week')],
 steps=['Create a Stock urgency widget and set the threshold.', 'Open Shopify’s checkout editor.', 'Add the block to the item list and save.'],
 know=['It runs on the checkout page, so it needs Shopify Plus.'],
 faq=[('Can I show low stock in Shopify checkout?', 'Yes, on Shopify Plus. The badge reads your real inventory and shows below the number you set.'), ('Is the count real?', 'Always. There is no setting to fake it.'), ('Does it reserve stock?', 'No. It shows the count and changes nothing about inventory.')],
 blog=[('shopify-checkout-low-stock-badge', 'Low-stock badges guide'), ('shopify-checkout-stock-level-honest-scarcity', 'Honest scarcity')], rel=['trust-badges', 'upsells', 'line-item-options'])
