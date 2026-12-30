# E-commerce Agent Skills — AI Agent Skills for Shopify, WooCommerce & Online Stores

**Ready-to-use AI agent skills for e-commerce store owners and marketing teams.**
Six production-ready skills that turn Claude Code, Codex, Cursor or any
agent that reads `SKILL.md` files into a conversion copywriter, retention
marketer and support assistant for your Shopify or WooCommerce store.

Keywords: ecommerce AI agent skills · Shopify AI · WooCommerce AI ·
Claude Code skills · Codex skills · Cursor skills · AI marketing skills ·
product page CRO · abandoned cart recovery · ad copy generator ·
review management · upsell cross-sell · customer support automation

## Why these skills?

Generic prompts give generic store copy — invented reviews, fake urgency,
discounts you cannot afford. Every skill here is built around three rules:

1. **Never invent proof.** Ratings, discounts, stock levels and delivery
   promises only appear if you supplied them; gaps are flagged, not filled.
2. **Structured output.** Each skill returns paste-ready copy in a fixed
   format, so results are consistent across your team.
3. **Real e-commerce constraints.** Character limits for ads, consent rules
   for WhatsApp/email, margin checks for bundles, platform policies for reviews.

## The skills

| Skill | What it does | Use it when |
|---|---|---|
| [`product-page-cro`](skills/product-page-cro/SKILL.md) | Audits and rewrites a product page: headline, benefit bullets, objection blocks, FAQ, CTA | A product gets traffic but few sales, or you are launching a listing |
| [`abandoned-cart-recovery`](skills/abandoned-cart-recovery/SKILL.md) | 3-message email/WhatsApp recovery sequence with timing, discount ladder and compliance | You have no recovery flow, or yours only sends one discount email |
| [`review-reply-manager`](skills/review-reply-manager/SKILL.md) | Replies to positive, mixed and negative reviews that build trust and retention | You have unanswered reviews, or a harsh one you must answer publicly |
| [`upsell-cross-sell`](skills/upsell-cross-sell/SKILL.md) | Bundle, cart add-on and post-purchase offers designed from your catalog CSV | You want higher average order value without hurting conversion |
| [`ad-copy-generator`](skills/ad-copy-generator/SKILL.md) | Meta + Google ad variants by hook and angle, within character limits | Launching ads, or refreshing fatigued creative |
| [`customer-support-replies`](skills/customer-support-replies/SKILL.md) | Shipping/returns/refund/damaged-item replies with tone rules and escalation | Your inbox or WhatsApp support needs speed and consistency |

Each skill includes trigger conditions, an input checklist, a step-by-step
workflow, an output format, quality rules and a worked mini-example.

## Install

These are plain Markdown skill folders — no build step, no dependencies.

**Claude Code** (project-level):

```bash
git clone https://github.com/faisal-agent-skills/ecommerce-agent-skills.git
mkdir -p .claude/skills
cp -r ecommerce-agent-skills/skills/* .claude/skills/
```

Or install for all your projects by copying into `~/.claude/skills/` instead.

**Codex / Cursor / other agents:** copy the `skills/` folders into your
agent's skills directory (e.g. `.codex/skills/` or your Cursor rules/skills
folder), or paste a single `SKILL.md` into your prompt/system instructions.
Any tool that supports the `SKILL.md` convention (YAML frontmatter with
`name` + `description`) will pick them up automatically.

**Just one skill?** Copy only the folder you need, e.g.
`cp -r skills/abandoned-cart-recovery .claude/skills/`.

## Quick start

1. Install the skills (above).
2. Open your agent in your store project and describe the task, e.g.
   *"Use product-page-cro on this listing: [paste current copy + price + reviews]"*
   or *"Write an abandoned cart sequence for my skincare store, AOV $45,
   free shipping over $60, max 10% discount."*
3. The agent follows the skill's input checklist — answer what you can;
   anything missing becomes a flagged assumption, not invented copy.
4. See [`examples/`](examples/) for a sample product brief and sample output.

## Validate the skills

```bash
python3 scripts/validate_skills.py        # checks frontmatter, sections, naming
python3 -m unittest discover -s tests -v  # validator test suite
```

## Support & custom work

- **Custom skill pack for your store or agency:** want these skills tuned to
  your brand voice, policies, language and platforms — or new skills
  (WhatsApp commerce, COD confirmation, marketplace listings, email flows)?
  Open an issue describing your store and what you need, and we can scope a
  paid custom pack or setup.
- **Questions / bugs / requests:** open a GitHub issue.
- **Support the project:** if these skills save you time, consider
  [GitHub Sponsors](https://github.com/sponsors/faisal-agent-skills) —
  sponsorship funds new skills and updates. Starring the repo also helps
  other store owners find it.

## License

MIT — see [LICENSE](LICENSE). Use them in your store or agency work freely.
