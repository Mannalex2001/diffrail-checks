# DiffRail Cite Swap

Compare short LaTeX edits for swapped citation keys, even when source counts match.

## Usage

> Compare the original \cite{north2024,south2025} with the edit \cite{north2024,east2026}. Which keys need review?

Expect south2025 to disappear and east2026 to appear. Both versions still contain two keys.

The check covers literal citation commands in short excerpts. It flags unfamiliar syntax for review and leaves the source unchanged.

[Try the free browser example](https://mannalex2001.github.io/diffrail-checks/latex-revision-check/) with sample data. No account or installation needed.

### Browser example

Select **Compare keys**. Both excerpts contain two distinct keys. The removed and added columns show the swap. Open **Review note** to preview or save the result as text.

![Both drafts contain two keys. The comparison removes cloud2024 and adds drift2026.](https://raw.githubusercontent.com/Mannalex2001/diffrail-checks/codex/demos/screenshots/latex-revision-check.png)

The command-line kit compares one main source across two folders. It lists changed keys and mention counts by line, and flags changes in selected files. Verify the sources and any included chapters separately.

[Read the Skillstore listing](https://skillstore.io/skills/mannalex2001-diffrail-cite-swap) or [get the free offline exercises](https://github.com/Mannalex2001/diffrail-checks/releases/latest). The attached ZIP includes a blank review card for this example.

## Worked example

**Can the same keys hide a missing citation?**

Before, line 1 ends with `\cite{north,south}` and line 2 ends with `\cite{north}`. After editing, only line 1 has a citation. The distinct keys still match. The count for `north` drops from two to one. Review the second claim with the author before restoring the citation.

## Optional command-line tool

Compare two project folders, locate changed citation counts by source line and check protected files with [LaTeX Revision Check · US$12](https://diffrail-tools-shop.fourthwall.com/products/latex-revision-check?utm_source=github&utm_medium=skill_readme&utm_campaign=diffrail&utm_content=cards_diffrail-cite-swap). This is a separate one-time purchase. The plugin below stays free.

For two checks, individual kits cost US$24 or US$27. For all three, the [US$29 toolkit](https://diffrail-tools-shop.fourthwall.com/products/diffrail-toolkit?utm_source=github&utm_medium=skill_readme&utm_campaign=diffrail&utm_content=all_from_cite-swap) includes handoff, layout and citation checks. It saves US$10 over buying all three separately.

## Install just this skill

Read [the skill instructions](SKILL.md) first. With Node.js and npm, run the command below in your project and choose your agent. If you use the Claude Code plugin below, skip this step.

```sh
npx skills add Mannalex2001/diffrail-checks --skill diffrail-cite-swap
```

The Skills CLI collects [installation telemetry](https://skills.sh/docs/cli) by default. The browser example works without an installation.

## Install in Claude Code

Use a current version of Claude Code. Add the marketplace once, then install this free plugin.

```sh
claude plugin marketplace add Mannalex2001/diffrail-checks
claude plugin install diffrail-cite-swap@diffrail-checks
```

Start a fresh session and ask Claude to review the example above. See the [skill instructions](SKILL.md).

This plugin contains text instructions. No hooks or external services are bundled. Your selected AI provider handles any content you give it. [Usage terms](LICENSE).

[Share feedback on this example](https://github.com/Mannalex2001/diffrail-checks/issues/new?title=LaTeX%20Revision%20example%20feedback). GitHub issues are public. Use fictional examples and leave out private text, code and account details.
