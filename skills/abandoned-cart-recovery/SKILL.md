---
name: abandoned-cart-recovery
description: Write a 3-message abandoned cart recovery sequence for email and WhatsApp — timing, subject lines, discount ladder and compliance. Use when a store wants to recover abandoned checkouts or carts on Shopify, WooCommerce or any e-commerce platform.
---

# Abandoned Cart Recovery

Most carts are abandoned for boring reasons: distraction, shipping shock, or "I'll compare first". This skill writes a short, polite sequence that removes each reason in turn — without training customers to wait for discounts.

## When to use

Trigger this skill when the user:
- Asks for abandoned cart/checkout emails, WhatsApp or SMS recovery messages
- Has a cart abandonment rate problem or no recovery flow at all
- Wants subject lines, timing or discount strategy for recovery
- Is setting up flows in Klaviyo, Shopify Email, Omnisend, Mailchimp or similar

## Inputs

- [ ] Store name, product/category in the cart, average order value
- [ ] Shipping cost and delivery time; free-shipping threshold if any
- [ ] Returns policy and any guarantee
- [ ] Margin headroom: maximum discount the store can afford (if any)
- [ ] Channels available and consent basis (email opt-in, WhatsApp opt-in)
- [ ] Brand tone and language(s) customers read
- [ ] Whether a discount code system exists (unique codes vs one shared code)

If margin is unknown, design the sequence to work with **no discount** and offer the ladder as an optional variant.

## Workflow

1. **Message 1 — Reminder (1–4 hours after abandonment, email + optional WhatsApp).** No discount. Subject lines: service tone ("You left something behind"), curiosity, or direct. Body: product image/name, one benefit line, shipping/returns reassurance, single CTA back to the pre-filled cart. WhatsApp version ≤ 60 words, one link.
2. **Message 2 — Objection removal (24 hours).** Answer the top reason people hesitate for this category (sizing, delivery time, quality, payment options incl. COD/installments if offered). Add one real review quote if supplied. Still no discount, or free shipping if the threshold is close.
3. **Message 3 — Last call (48–72 hours).** Only now introduce the incentive if the store allows one: smallest effective step first (free shipping → 5–10% → gift). Unique, single-use code with a real expiry (24–48h). State the expiry plainly; never fake a deadline that resets.
4. **Discount ladder rules**: never start with the biggest discount; never stack recovery codes with site-wide sales unless intended; exclude recent purchasers and full-price repeat buyers from discount steps if the tool allows.
5. **Suppression & compliance**: stop the sequence the moment an order is placed; one channel per step unless the user opts into both; every message carries an unsubscribe/opt-out; WhatsApp/SMS only to opted-in numbers, within local sending hours, using approved templates where the platform requires them; identify the store in the first line.
6. **Measurement plan**: track recovery rate per step, revenue per recipient, unsubscribe rate, and discount share of recovered orders. Suggest an A/B test for subject line (step 1) and discount vs no-discount (step 3).

## Output format

```markdown
## Sequence overview (timing table: step, delay, channel, goal, incentive)
## Message 1 / 2 / 3 — each with:
   Subject line options (3) + preview text
   Email body (short paragraphs, one CTA)
   WhatsApp version (if requested)
## Discount ladder & code rules
## Compliance & suppression checklist
## What to measure / first A/B test
```

## Quality rules

- One CTA per message; the link must restore the cart, not dump the buyer on the homepage.
- No fake urgency, fake stock counts or resetting countdowns.
- Personalise with the actual product name; generic "your items" copy converts worse and reads as spam.
- Keep email body under ~120 words; the product image does the heavy lifting.
- Respect consent law (GDPR/CAN-SPAM/local rules): recovery messages are marketing unless a genuine transactional basis exists — when unsure, say so and recommend checking.
- Never promise delivery dates or discounts the store has not confirmed.

## Example

Input: "Skincare store, AOV $45, free shipping over $60, 30-day returns, can afford 10% max, email + WhatsApp opt-in."

Output (excerpt):

> **Step 1 (+2h, email):** Subject: "Your cart is saved, [Name]" — body shows the serum, "Free shipping kicks in at $60 — you're $15 away", CTA "Complete my order".
> **Step 2 (+24h, WhatsApp):** "Hi [Name], it's GlowLab — most first orders ask about sensitivity. Our serum is fragrance-free and covered by 30-day returns: [link]. Reply STOP to opt out."
> **Step 3 (+72h, email):** Subject: "10% off ends tomorrow" — unique code, real 24h expiry, no stacking.
