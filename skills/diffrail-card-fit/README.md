# DiffRail Card Fit

Inspect one translated product card for a clipped title or a price collision.

## Usage

> A Traditional Chinese product title needs 280 CSS pixels in a 190-pixel box. What evidence would show whether the label is clipped or overlaps the price?

Expect a request to check the clipping ancestor, visible text and price rectangles. A 90-pixel width difference alone cannot tell you which words remain visible.

Provide a screenshot or a trusted local preview. A screenshot alone supports visual observations. Accurate measurements require a rendered page.

[Try the free browser example](https://mannalex2001.github.io/diffrail-checks/multilingual-layout-check/) with sample data. No account or installation needed.

### Browser example

Select **Bilingual label**, narrow the window and compare the two cards. The number of clipped pixels depends on fonts and window size. Open **Review note** to preview or save the result as text.

![The bilingual title clips on one line and fits when wrapping is allowed.](https://raw.githubusercontent.com/Mannalex2001/diffrail-checks/codex/demos/screenshots/multilingual-layout-check.png)

The example measures its own cards. To check a real shop layout, the command-line kit needs a local page, CSS selectors and Chromium. A public shop URL alone is insufficient.

[Read the Skillstore listing](https://skillstore.io/skills/mannalex2001-diffrail-card-fit) or [get the free offline exercises](https://github.com/Mannalex2001/diffrail-checks/releases/latest). The attached ZIP includes a blank review card for this example.

## Worked example

**Does 90 px of overflow prove a price collision?**

A title needs 280 px in a 190 px box. With an ellipsis and hidden overflow, part of the title can disappear while the full price stays visible. With visible overflow, check whether the text actually crosses the price in both axes. Record clipping and overlap separately. After enabling wrapping, check the next row too.

## Optional command-line tool

Test your local product grid in Chromium at ten widths and review the flagged elements with [Multilingual Layout Check · US$15](https://diffrail-tools-shop.fourthwall.com/products/multilingual-layout-check?utm_source=github&utm_medium=skill_readme&utm_campaign=diffrail&utm_content=cards_diffrail-card-fit). This is a separate one-time purchase. The plugin below stays free.

**Example for a client review.** The included broken grid flagged 25 findings across ten viewport widths. The corrected example flagged zero. For your own review, keep the same selectors and widths across both runs and attach the before and after reports. These counts describe the sample grids only.

For two checks, individual kits cost US$24 or US$27. For all three, the [US$29 toolkit](https://diffrail-tools-shop.fourthwall.com/products/diffrail-toolkit?utm_source=github&utm_medium=skill_readme&utm_campaign=diffrail&utm_content=all_from_card-fit) includes handoff, layout and citation checks. It saves US$10 over buying all three separately.

## Install just this skill

Read [the skill instructions](SKILL.md) first. With Node.js and npm, run the command below in your project and choose your agent. If you use the Claude Code plugin below, skip this step.

```sh
npx skills add Mannalex2001/diffrail-checks --skill diffrail-card-fit
```

The Skills CLI collects [installation telemetry](https://skills.sh/docs/cli) by default. The browser example works without an installation.

## Install in Claude Code

Use a current version of Claude Code. Add the marketplace once, then install this free plugin.

```sh
claude plugin marketplace add Mannalex2001/diffrail-checks
claude plugin install diffrail-card-fit@diffrail-checks
```

Start a fresh session and ask Claude to review the example above. See the [skill instructions](SKILL.md).

This plugin contains text instructions. No hooks or external services are bundled. Your selected AI provider handles any content you give it. [Usage terms](LICENSE).

[Share feedback on this example](https://github.com/Mannalex2001/diffrail-checks/issues/new?title=Multilingual%20Layout%20example%20feedback). GitHub issues are public. Use fictional examples and leave out private text, code and account details.
