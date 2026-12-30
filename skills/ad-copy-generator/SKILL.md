---
name: ad-copy-generator
description: Generate Meta (Facebook/Instagram) and Google ad copy variants from a product brief — hooks, angles, primary text, headlines and CTAs within character limits. Use when launching or refreshing paid ads for an e-commerce product.
---

# Ad Copy Generator

One product, many reasons to buy. This skill turns a short brief into structured, testable ad variants — different hooks and angles, not the same sentence reworded ten times.

## When to use

Trigger this skill when the user:
- Is launching Meta/Facebook/Instagram or Google ads for a product
- Shares a product brief, landing page or listing and asks for ad copy
- Needs fresh creative angles because current ads fatigued (CTR dropping)
- Wants headlines/descriptions for Google Search or Performance Max asset groups

## Inputs

- [ ] Product, price, offer (discount, free shipping, guarantee) — only real offers
- [ ] Target audience: who, where, what they currently use instead
- [ ] Main benefit and proof (reviews, numbers, demo-able feature)
- [ ] Landing page promise, so ad and page match
- [ ] Platform(s): Meta feed/Reels, Google Search, PMax, TikTok captions
- [ ] Brand tone, banned words, compliance constraints (health/finance claims, before/after rules)
- [ ] Language and currency of the audience

If proof or offer details are missing, write copy that does not need them and list what to collect.

## Workflow

1. **Pick 4 angles** from: problem/pain, outcome/transformation, social proof, comparison vs the old way, curiosity/demo, offer/urgency (only if real), identity ("for busy mums", "for home baristas"). State why each angle fits this audience.
2. **Meta variants (per angle)**: hook line (first 40 characters must earn the stop), primary text 40–90 words, headline ≤ 40 characters, description ≤ 30 characters, CTA button choice (Shop Now / Learn More / Get Offer). Write 2 hooks per angle so creative can be tested.
3. **Google Search variants**: 10–15 headlines ≤ 30 characters each (mix keyword, benefit, offer, trust), 4 descriptions ≤ 90 characters, suggested sitelinks/callouts if useful. Pinning suggestion: keyword headline to position 1 only.
4. **Message match check**: every claim in the ad must appear on the landing page; flag mismatches instead of papering over them.
5. **Compliance pass**: no personal-attribute callouts on Meta ("Are you overweight?" style), no unsubstantiated health/income claims, no fake before/after, prices and discounts exactly as on site, currency correct.
6. **Testing plan**: launch angles as separate ads against one audience; kill rule (e.g. after ~2× target CPA spend with no purchase), winner iteration (new hook on winning angle before new audience).

## Output format

```markdown
## Angles chosen (and why)
## Meta ads — per angle: Hook A/B, Primary text, Headline, Description, CTA
## Google ads — headlines (with character counts), descriptions, sitelinks/callouts
## Compliance & message-match notes
## Launch/test plan
```

Always show character counts for Google assets and Meta headlines.

## Quality rules

- Hooks name a concrete moment or result, not vague hype ("game-changer", "revolutionary" are banned unless the user insists).
- One angle per ad; mixing proof + discount + comparison in one ad tests nothing.
- Numbers only if real and supplied (rating, review count, % off, delivery time).
- Write in the audience's language and reading level; short sentences for feed copy.
- Every variant must be meaningfully different — if two hooks could be swapped without noticing, rewrite one.
- Respect platform character limits exactly; count, do not estimate.

## Example

Input: "Insulated bottle $29, 24h cold, fits cup holders, 4.8★ from 412 reviews, free shipping over $50, audience: commuters/gym-goers, Meta + Google."

Output (excerpt):

> **Angle: outcome** — Hook A: "Poured at 6am. Still icy at 6pm." Primary text: "…★4.8 from 412 commuters… fits standard cup holders… 30-day returns." Headline: "24-Hour Cold, Cup-Holder Fit" (29 chars) · CTA: Shop Now.
> **Google headlines:** "Insulated Steel Bottle" (22) · "Keeps Drinks Cold 24h" (21) · "4.8★ — 412 Reviews" (18) · "Free Shipping Over $50" (22).
