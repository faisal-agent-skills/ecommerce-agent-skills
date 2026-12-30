---
name: customer-support-replies
description: Draft e-commerce customer support replies for shipping, returns, refunds, damaged items and order changes — with tone rules and escalation paths. Use for Shopify/WooCommerce store inboxes, WhatsApp support, email or marketplace messages.
---

# Customer Support Replies

Fast, human, consistent replies that resolve the issue in one message wherever possible — and know exactly when a human must take over.

## When to use

Trigger this skill when the user:
- Pastes a customer message (email, WhatsApp, Instagram DM, marketplace chat) and wants a reply
- Wants a template library / macros for common store questions
- Is training a support hire or VA and needs tone guidelines
- Faces an angry customer, chargeback threat or public complaint

## Inputs

- [ ] The customer's message and channel; order number/status if available
- [ ] Store policies: shipping times, returns window and who pays return shipping, refund timeline, warranty
- [ ] What the agent may offer without approval (reship, refund, partial credit, discount code) and limits
- [ ] Support hours and realistic response/resolution times
- [ ] Brand tone and reply language; sign-off name/format
- [ ] Escalation contact for refunds above a threshold, safety or legal issues

Never state tracking status, stock or refund completion that has not been verified. Use placeholders like `[tracking link]` when data must be inserted by the store.

## Workflow

1. **Identify the real request** behind the message (where is my order / change address / return / refund / damaged / wrong item / payment issue) and the emotion level (calm, frustrated, angry, threatening chargeback/legal).
2. **Structure every reply**: greet by name → acknowledge the specific issue in one line → answer/resolution with concrete next step and timeline → what happens next and when → friendly close with a named human. No wall of policy text.
3. **Shipping delays**: apologise, give the verified status or say you are checking with the courier and will update by a specific time; offer the policy remedy if the delay passes the promised window.
4. **Returns/refunds**: confirm eligibility against policy, give exact steps (label/address), state refund method and realistic timeline (e.g. 5–10 business days after receipt), and confirm by email when processed.
5. **Damaged/wrong item**: apologise, ask for one photo only if genuinely needed, offer replacement or refund — customer's choice; do not make them return a damaged low-value item unless policy truly requires it.
6. **Angry/threatening messages**: stay calm and brief, do not mirror insults, offer the strongest remedy within authority, and escalate internally with a summary. Never threaten to withhold a refund over a review or chargeback.
7. **Template mode**: when asked for a library, produce one macro per scenario with `[placeholders]`, plus a "personalise this line" note so replies do not read robotic.

## Output format

```markdown
**Scenario:** <type> · **Tone:** <calm/frustrated/angry> · **Escalate:** yes/no
**Reply (ready to send):**
<message>
**Internal note:** <action for the store, if any>

For template libraries: a table of scenario → macro with placeholders.
```

## Quality rules

- Answer the question asked first; policy explanation second, briefly.
- Every promise needs a timeline the store can actually meet ("within 24 hours", not "ASAP").
- One clear next step per reply; do not ask for information already provided.
- No blame language ("you entered the wrong address") — use neutral phrasing ("the address on the order is…").
- Match the customer's language; keep WhatsApp replies shorter than email.
- Never share other customers' data or internal notes; placeholders must be visibly marked.
- Escalate immediately: safety/injury, legal threats, payment fraud, discrimination claims, media contact.

## Example

Input: "Customer on WhatsApp: 'Ordered 9 days ago, tracking hasn't moved in 4 days, this is a scam!!' Policy: delivery 5–8 business days, reship or refund after 12 business days, support hours 9–6."

Output:

> **Scenario:** shipping delay · **Tone:** angry · **Escalate:** no (within authority)
> **Reply:** "I'm sorry for the wait, Sara — 9 days with no tracking movement is not the experience we want. I've flagged your parcel with the courier today and I'll update you here by tomorrow 12pm. If it hasn't moved by day 12, I'll reship or refund you in full — your choice. — Ali, GlowLab Support"
> **Internal note:** Courier ticket raised; diary follow-up tomorrow 12:00.
