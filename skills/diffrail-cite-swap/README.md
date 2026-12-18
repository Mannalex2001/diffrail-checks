# DiffRail Cite Swap

Compare short LaTeX edits for swapped citation keys, even when source counts match.

## Try a case

> Compare the original \cite{north2024,south2025} with the edit \cite{north2024,east2026}. Which keys need review?

Expect south2025 to disappear and east2026 to appear. Both versions still contain two keys.

The check covers literal citation commands in short excerpts. It flags unfamiliar syntax for review and leaves the source unchanged.

[Try the free browser example](https://mannalex2001.github.io/diffrail-checks/latex-revision-check/) with sample data. No account or installation needed.

## Optional command-line tool

Compare two project folders, locate changed citation counts by source line and check protected files with [LaTeX Revision Check · US$12](https://diffrail-tools-shop.fourthwall.com/products/latex-revision-check?utm_source=github&utm_medium=skill_readme&utm_campaign=diffrail&utm_content=diffrail-cite-swap). This is a separate one-time purchase. The plugin below stays free.

## Install in Claude Code

Use a current version of Claude Code. Add the marketplace once, then install this free plugin.

```sh
claude plugin marketplace add Mannalex2001/diffrail-checks
claude plugin install diffrail-cite-swap@diffrail-checks
```

Start a fresh session and ask Claude to review the example above. See the [skill instructions](SKILL.md).

This plugin contains text instructions. No hooks or external services are bundled. Your selected AI provider handles any content you give it. [Usage terms](LICENSE).
