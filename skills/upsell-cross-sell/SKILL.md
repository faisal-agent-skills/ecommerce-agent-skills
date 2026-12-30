---
name: upsell-cross-sell
description: Design upsell, cross-sell and bundle offers from a product catalog CSV to raise average order value. Use for Shopify/WooCommerce cart drawers, product-page bundles, post-purchase offers and email recommendations.
---

# Upsell & Cross-Sell Planner

Good offers feel like help, not pressure: the right add-on, at the moment it makes sense, priced so the decision is easy.

## When to use

Trigger this skill when the user:
- Shares a product catalog (CSV/export) and asks what to bundle or recommend
- Wants to raise average order value (AOV) on Shopify/WooCommerce
- Is setting up cart-drawer offers, "frequently bought together", or post-purchase upsells (e.g. Zipify, Rebuy, native Shopify functions)
- Asks which products to put in a bundle, gift set or subscription

## Inputs

- [ ] Catalog CSV with columns: product name/SKU, price, cost or margin if available, category, bestseller flag or units sold
- [ ] Current AOV and free-shipping threshold
- [ ] Placement(s): product page, cart drawer, checkout, post-purchase, email
- [ ] Constraints: products never to discount, low-stock items to avoid pushing, margin floor
- [ ] Any existing bundles/offers and their performance, if known

If margin data is missing, rank by price fit and relevance only, and say margin checks are still needed before discounting bundles.

## Workflow

1. **Read the catalog** and group products into: hero products (top sellers/traffic drivers), complements (used with a hero), consumables/refills, and giftable add-ons. Note price bands.
2. **Pairing rules**: complements must solve the next problem after purchase (case for the device, refill for the starter kit, care product for the material). Reject pairings that are merely same-category alternatives — that is a comparison, not a cross-sell.
3. **Price-fit check**: cart add-ons should typically sit at 10–30% of the hero price; bundles should land just above the free-shipping threshold or at a round psychological price. Show the maths for each offer.
4. **Design 3 offer types**:
   - *Bundle* (product page): hero + 1–2 complements, small saving (5–15%) only if margin allows, named by outcome ("Complete Morning Routine Kit").
   - *Cart add-on* (drawer): one low-friction item, one-click add, framed as "Pairs well with…" plus the free-shipping progress nudge if close.
   - *Post-purchase upsell* (after payment, one click): the higher-value upgrade or refill subscription; never an item that makes the original purchase feel incomplete.
5. **Copy for each offer**: headline, one-line reason, price framing (compare-at only if real), CTA text.
6. **Guardrails**: cap offers at one per placement; suppress offers for items already in cart; do not push low-stock or low-rated products; test one variable at a time and define the success metric (AOV, attach rate, conversion rate must not drop).

## Output format

```markdown
## Catalog summary (heroes, complements, consumables, price bands)
## Recommended offers (table: placement, offer, items, price, saving, why it works)
## Copy for each offer (headline, reason line, CTA)
## Setup notes (suppression rules, free-shipping interplay)
## Test plan (first test, metric, minimum runtime/orders)
```

## Quality rules

- Relevance over margin: an irrelevant high-margin add-on hurts conversion and trust.
- Every bundle price must show its arithmetic; no invented compare-at prices.
- Do not recommend discounting the hero product itself as an "upsell".
- Subscriptions only for genuinely consumable products, with skip/cancel stated up front.
- Flag any pairing where compatibility is uncertain (sizes, models, ingredients) instead of assuming.
- Keep the number of offers small: 3–6 strong offers beat 20 weak ones.

## Example

Input (catalog excerpt): Ceramic Pour-Over Set $48 (bestseller), Paper Filters 100-pack $9 (cost $3), Gooseneck Kettle $39, Whole-Bean Coffee 250g $16 (consumable). AOV $52, free shipping over $75.

Output (excerpt):

> **Bundle (product page):** "Complete Pour-Over Kit" — Set + Kettle + Filters = $96 → $86 (save $10). Lands above the $75 free-shipping line; filters remove the #1 post-purchase frustration.
> **Cart add-on:** Filters $9 — "You'll need these by week two. Add now, skip a second shipping fee." (19% of hero price, one-click.)
> **Post-purchase:** Coffee subscription $16/2 weeks, skip anytime — consumable refill, does not undermine the original purchase.
