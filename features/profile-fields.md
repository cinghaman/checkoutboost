# Custom Profile Fields for Shopify Customer Accounts

> Profile fields add your own questions to the Shopify customer profile page: text, a date or a choice. Answers show in the app and can be saved to a field on the customer in Shopify admin. A birthday question can show a code on the account pages during the customer’s birthday month, and start a Shopify Flow workflow when that month begins.

- Page: https://smartcheckoutwidgets.com/features/profile-fields/
- Shows on: Account
- Shopify plan: Shopify Basic and up, with new customer accounts
- App plan: Growth, Advanced and Pro
- Setup: Five minutes
- Install: https://apps.shopify.com/smart-checkout-widgets
- Last reviewed: 2026-12-10

## How it works

1. **Your questions.** Birthday and usual size, on their profile.
2. **A date.** They add a birthday.
3. **A choice.** They pick a size from your list.
4. **Saved.** In the app, and on the customer if you allow it.

## What you can do

- **Three answer types:** Text, a date, or a pick from your list.
- **Saved in Shopify:** Optionally to a Profile answers field on the customer, as JSON. Segments and email tools can’t read the birthday from it directly.
- **Birthday offers:** Signed-in customers on new customer accounts see the questions, and a block shows them a code during their birthday month when they visit. The app sends no email itself, but a Shopify Flow trigger fires when the month starts. Guest-checkout stores collect nothing.
- **Private:** Answers are deleted when Shopify asks to erase a customer’s data.

## When to use it

- Clothing: Usual size
- Beauty: Skin type
- Every store: Birthday, with a code on their account that month

## Set it up

1. Create a Profile fields block and write your questions.
2. In Shopify’s checkout editor, open the page and add Account blocks.
3. Save, then sign in to your store to check it.

## Good to know

- Needs Shopify’s new customer accounts. Legacy accounts cannot show app blocks.
- Only signed-in customers see the questions. If most of your customers check out as guests, few answers will come in.
- The app sends no email itself. To send one, use the “Customer’s birthday month started” trigger in Shopify Flow.
- Keep each question’s key the same once people have answered.
- Ask only for what you will use.

## Questions

### Can I collect customer birthdays on Shopify?

Yes, from signed-in customers. Add a date question with the key “birthday” and use it to show a block, such as a discount code, on their account pages during their birthday month.

### Does it send a birthday email?

Not by itself. Customers see the offer when they visit their account that month. For an email, start a Shopify Flow workflow with the trigger “Customer’s birthday month started”. It fires once a year for each customer.

### Where are the answers saved?

In the app’s Customer accounts page and, with your permission, in one JSON field called Profile answers on the customer in Shopify admin. Shopify segments, Shopify Email and Klaviyo can’t filter on a birthday inside it.

### Do customers have to answer?

No. Questions sit on the profile page and never block an order.

### Do I need Shopify Plus for profile fields?

No. It works on Basic, Shopify, Advanced and Plus, with Shopify’s new customer accounts. Shopify’s own Starter plan cannot run it.

### What does it cost?

It is included from the Growth plan at $29 a month, for up to 1,000 orders, with a 7-day free trial.
