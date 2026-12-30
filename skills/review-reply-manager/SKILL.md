---
name: review-reply-manager
description: Reply to e-commerce product reviews — positive, negative and mixed — in a way that builds trust and turns complaints into retention. Use for Shopify, WooCommerce, Amazon, Google or marketplace reviews, in bulk or one by one.
---

# Review Reply Manager

Future buyers read your replies more than the reviews. A calm, specific reply to a 1-star review sells more than ten generic "Thanks!" replies to 5-star ones.

## When to use

Trigger this skill when the user:
- Pastes one or more product reviews and wants replies drafted
- Has a backlog of unanswered reviews on Shopify, WooCommerce, Amazon, Google, Etsy, Daraz or similar
- Wants templates/SOPs for their team to answer reviews consistently
- Faces a harsh or unfair review and needs a professional public response

## Inputs

- [ ] The review text, star rating, product name, platform
- [ ] Reviewer name (first name only in the reply) and order facts if known
- [ ] Store policies that may apply: returns window, warranty, shipping times
- [ ] What the store can actually offer (replacement, refund, partial credit, support email/WhatsApp)
- [ ] Brand tone and reply language; any words/phrases the brand avoids
- [ ] For bulk work: the full list, so replies do not repeat each other

Never invent order details, tracking status or compensation the store has not approved.

## Workflow

1. **Classify each review**: promoter (4–5★), passive/mixed (3★), detractor (1–2★), or needs-escalation (safety issue, legal threat, discrimination claim, payment dispute). Escalations get a short holding reply plus an internal note — never debate them in public.
2. **Positive replies (2–3 sentences)**: thank by name, echo the specific thing they praised (proves a human read it), add one helpful tip or related product only if natural, invite them back. Vary openings across a batch.
3. **Mixed replies**: thank them, name the specific friction, state what you are changing or how to get a better result, offer a direct contact. Do not argue with their rating.
4. **Negative replies — the 4-part structure**: (a) thank + apologise for the experience without admitting unproven facts, (b) show you understood the exact problem, (c) state the concrete fix available under policy (replacement/refund/support), (d) move details to a private channel with a named contact and response-time promise the store can keep.
5. **Fake/unfair reviews**: stay polite, state verifiable facts briefly ("we can't find an order under this name — please contact us so we can help"), and note the platform's report process separately for the owner. Never accuse the reviewer publicly.
6. **Batch mode**: return a table (review excerpt → rating → reply) and flag any reply that needs owner approval before posting (refunds, safety, legal).

## Output format

```markdown
For each review:
**Review (★ rating, product):** "<short excerpt>"
**Reply:** <ready-to-post text>
**Internal note:** <only if action/approval needed>

Plus, when asked: a one-page reply SOP with do/don't examples.
```

## Quality rules

- Specific beats generic: reference the product and the exact point raised.
- Never copy-paste the same reply twice in a visible batch; vary structure and wording.
- No discount bribery for changing a review ("we'll refund if you edit this") — it violates most platforms' policies.
- Keep replies under ~80 words; long defensive replies read as guilty.
- Apologise for the experience, not for facts you have not verified.
- Match the reviewer's language; keep tone warm even when the review is rude.
- Do not share personal data (full name, address, order number) in public replies.

## Example

Input: 1★ — "Bottle leaked all over my gym bag. Total waste of money." (steel bottle, 30-day returns, support@store.example)

Output:

> **Reply:** "I'm really sorry it leaked, Ahmed — that's exactly what this bottle is supposed to prevent. A faulty seal is covered by our 30-day returns, so we can replace it or refund you in full. Please email support@store.example with your order number and we'll sort it today."
> **Internal note:** Check batch seal complaints this week; if 3+, pause listing and inspect stock.
