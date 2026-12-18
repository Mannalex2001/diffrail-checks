# DiffRail Card Fit

Inspect one translated product card for a clipped title or a price collision.

## Try a case

> A Traditional Chinese product title needs 280 CSS pixels in a 190-pixel box. What evidence would show whether the label is clipped or overlaps the price?

Expect a request to check the clipping ancestor, visible text and price rectangles. A 90-pixel width difference alone cannot tell you which words remain visible.

Provide a screenshot or a trusted local preview. A screenshot alone supports visual observations. Accurate measurements require a rendered page.

[Try the free browser example](https://mannalex2001.github.io/diffrail-checks/multilingual-layout-check/) with sample data. No account or installation needed.

## Optional command-line tool

Test your local product grid in Chromium at ten widths and review the flagged elements with [Multilingual Layout Check · US$15](https://diffrail-tools-shop.fourthwall.com/products/multilingual-layout-check?utm_source=github&utm_medium=skill_readme&utm_campaign=diffrail&utm_content=diffrail-card-fit). This is a separate one-time purchase. The plugin below stays free.

## Install in Claude Code

Use a current version of Claude Code. Add the marketplace once, then install this free plugin.

```sh
claude plugin marketplace add Mannalex2001/diffrail-checks
claude plugin install diffrail-card-fit@diffrail-checks
```

Start a fresh session and ask Claude to review the example above. See the [skill instructions](SKILL.md).

This plugin contains text instructions. No hooks or external services are bundled. Your selected AI provider handles any content you give it. [Usage terms](LICENSE).
