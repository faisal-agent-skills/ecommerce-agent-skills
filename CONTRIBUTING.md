# Contributing

Thanks for helping improve these e-commerce agent skills.

## Adding or editing a skill

1. Each skill lives in `skills/<skill-name>/SKILL.md`. The folder name must
   match the `name` in the YAML frontmatter (lowercase, hyphens).
2. Frontmatter needs a `name` and a `description` that says what the skill
   does **and when to use it** — agents use the description to decide whether
   to trigger the skill.
3. Every skill must contain these sections, in order:
   `## When to use`, `## Inputs`, `## Workflow`, `## Output format`,
   `## Quality rules`, `## Example`.
4. Keep the core rule intact: skills must never instruct an agent to invent
   reviews, discounts, stock levels, delivery promises or other proof.
5. Write original content only. Do not copy text from other skill packs,
   courses or templates.

## Before opening a pull request

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

Both must pass. If you change the validator, add or update tests in
`tests/test_validate_skills.py`.

## Reporting issues

Open a GitHub issue with the skill name, the input you gave your agent, and
what came out wrong. Real store examples (with private data removed) are the
most useful contributions of all.
