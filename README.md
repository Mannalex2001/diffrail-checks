# DiffRail Tools · Free demos

[繁體中文試用指南 · 測試交接、雙語排版、LaTeX 引用](https://mannalex2001.github.io/diffrail-checks/zh-hant/)

Try these three review questions with fictional data. Each browser example works without a login. The optional paid kits check your own local projects.

| Free demo | Try this | Full kit |
| --- | --- | --- |
| [Agent Handoff Check](https://mannalex2001.github.io/diffrail-checks/agent-handoff-check/) | Choose **New build**. In the JSON preview, why can `receipt.outcome` be `PASS` while `targetOutcome` is `UNKNOWN`? Switch to **Fresh pass** to check. | [US$12 · View kit](https://diffrail-tools-shop.fourthwall.com/products/agent-handoff-check?utm_source=github&utm_medium=readme&utm_campaign=diffrail&utm_content=demo_table_agent-handoff-check) |
| [Multilingual Layout Check](https://mannalex2001.github.io/diffrail-checks/multilingual-layout-check/) | Select **Long code**. Can you still read the last four characters? Compare the single line with the wrapping card at the same width. | [US$15 · View kit](https://diffrail-tools-shop.fourthwall.com/products/multilingual-layout-check?utm_source=github&utm_medium=readme&utm_campaign=diffrail&utm_content=demo_table_multilingual-layout-check) |
| [LaTeX Revision Check](https://mannalex2001.github.io/diffrail-checks/latex-revision-check/) | Select **Compare keys**. Both excerpts have two keys, yet `cloud2024` disappears and `drift2026` appears. | [US$12 · View kit](https://diffrail-tools-shop.fourthwall.com/products/latex-revision-check?utm_source=github&utm_medium=readme&utm_campaign=diffrail&utm_content=demo_table_latex-revision-check) |

**Can you spot a missing citation after the keys match?** In the [live LaTeX demo](https://mannalex2001.github.io/diffrail-checks/latex-revision-check/), change `drift2026` to `cloud2024` in **After**. Compare again. The list of changes clears, yet the total drops from three mentions to two. Read the second sentence to see why.

Open **Review note** under any result to preview or save a plain text summary for a teammate. A handoff note identifies the build to retest. A layout note records the browser width and the measured overflow without the product name. A citation note lists changed keys without the surrounding prose. Check the note before sharing it.

[Download the free offline review cards and examples](https://github.com/Mannalex2001/diffrail-checks/releases/latest). Under **Assets**, choose `diffrail-free-*.zip`. Extract it and open `REVIEW-CARDS.txt` beside `index.html`. Already cloned the repository? Open [the review cards](REVIEW-CARDS.txt) beside the local demo. The third card shows how two drafts can have the same keys and counts while citing different sources in one sentence.

## Full tools

Before you buy, inspect a worked report and the setup requirements for each kit. See [a missing second citation](https://mannalex2001.github.io/diffrail-checks/latex-revision-check/#sample-report), [three stale passes](https://mannalex2001.github.io/diffrail-checks/agent-handoff-check/#sample-report) or [a 24 px price overlap](https://mannalex2001.github.io/diffrail-checks/multilingual-layout-check/#sample-report).

The browser checks are free. Each optional kit is a one-time download for your computer. You can use it without an AI subscription.

| Kit | Setup | What we saw with the included examples |
| --- | --- | --- |
| [Agent Handoff · US$12](https://diffrail-tools-shop.fourthwall.com/products/agent-handoff-check?utm_source=github&utm_medium=readme&utm_campaign=diffrail&utm_content=full_tools_agent-handoff-check) | Python 3.10+ with the standard library | On build 19, all 3 checks match the fresh record. Switch to the build 18 record and 0 of 3 match. The report lists what needs a rerun. It never runs tests or grants approval. |
| [Multilingual Layout · US$15](https://diffrail-tools-shop.fourthwall.com/products/multilingual-layout-check?utm_source=github&utm_medium=readme&utm_campaign=diffrail&utm_content=full_tools_multilingual-layout-check) | Node.js 20+ and npm. Download Playwright and Chromium on first setup. | Across 10 widths the broken grid produced 25 findings and the fixed grid produced 0. For your own grid, use local HTML and configure the CSS selectors. |
| [LaTeX Revision · US$12](https://diffrail-tools-shop.fourthwall.com/products/latex-revision-check?utm_source=github&utm_medium=readme&utm_campaign=diffrail&utm_content=full_tools_latex-revision-check) | Python 3.10+ with the standard library | Both drafts have 2 distinct keys. The report locates a swap on line 4, a missing repeat on line 5 and a changed data file. Check the sources yourself before submitting. |

Need all three? The [US$29 bundle](https://diffrail-tools-shop.fourthwall.com/products/diffrail-toolkit?utm_source=github&utm_medium=readme&utm_campaign=diffrail&utm_content=full_tools_bundle) saves US$10 compared with buying each kit separately. Choose the bundle alone to avoid paying twice. Each kit includes sample files, tests, instructions and an optional coding-agent skill.

### What to expect on your first run

Unzip the download. If you chose the bundle, start with `START-HERE.txt`. Open a terminal in your chosen kit’s folder and follow the example in its `README.md`.

The examples with deliberate changes return exit code `1` to flag findings for review. Start with the report to see which check triggered it.

### Where did you get stuck?

[Share a public note on GitHub](https://github.com/Mannalex2001/diffrail-checks/issues/new). Name the demo, the step you tried and what you expected to see. Use fictional examples. Leave out personal details, private files, order information and unpublished work.

## Free agent skills

Read the three public listings on Skillstore before choosing a skill. You can try the same task in a browser without installing anything.

| Skillstore listing | Browser exercise | What to record |
| --- | --- | --- |
| [Test Receipt](https://skillstore.io/skills/mannalex2001-diffrail-test-receipt) | [Choose Missing receipt, then New build](https://mannalex2001.github.io/diffrail-checks/agent-handoff-check/) | Which build still needs a test? |
| [Card Fit](https://skillstore.io/skills/mannalex2001-diffrail-card-fit) | [Select Long code and narrow the window](https://mannalex2001.github.io/diffrail-checks/multilingual-layout-check/) | At the same width, does wrapping recover the clipped text? |
| [Cite Swap](https://skillstore.io/skills/mannalex2001-diffrail-cite-swap) | [Restore cloud2024 in place of drift2026](https://mannalex2001.github.io/diffrail-checks/latex-revision-check/) | Compare again. Which repeated mention is still missing? |

These short instructions work with supplied examples. Read a skill before installing it. All three consist of text and optional interface metadata. Run the following command in a terminal with Node.js and npm to list them without installing.

```sh
npx skills add Mannalex2001/diffrail-checks --list
```

To install just one, replace `--list` with `--skill diffrail-test-receipt`, or choose another name from the table.

| Skill | Example input | What to look for |
| --- | --- | --- |
| [diffrail-test-receipt](skills/diffrail-test-receipt/SKILL.md) | “The test passed on build 18. Can I use that for build 19?” | The earlier pass is stale. |
| [diffrail-card-fit](skills/diffrail-card-fit/SKILL.md) | “My label needs 280 px and its box is 190 px. Is it clipped?” | Verify the overflow setting and visible rendering before deciding. |
| [diffrail-cite-swap](skills/diffrail-cite-swap/SKILL.md) | “Compare `\cite{a,b}` to `\cite{a,c}`.” | One removed key and one addition, despite equal totals. |

The browser demos work independently. An agent may share inputs with its provider according to your settings. Use sample data or an approved environment.

## Free Claude Code plugins

Add the marketplace once in your terminal, then run the install command for each check you want. Each plugin uses the corresponding skill above. Choose one installation method to avoid loading duplicate instructions.

```sh
claude plugin marketplace add Mannalex2001/diffrail-checks
claude plugin install diffrail-test-receipt@diffrail-checks
claude plugin install diffrail-card-fit@diffrail-checks
claude plugin install diffrail-cite-swap@diffrail-checks
```

Start a fresh Claude Code session. Try one case with the free plugin. For repeated checks on project files, the optional command-line kits include local tests and sample reports.

| Ask Claude Code | Optional full tool |
| --- | --- |
| `/diffrail-test-receipt:diffrail-test-receipt checkout.total passed on build 18. Can I hand over build 19?` | [Check every required test against a JSON record · US$12](https://diffrail-tools-shop.fourthwall.com/products/agent-handoff-check?utm_source=github&utm_medium=plugin&utm_campaign=diffrail&utm_content=plugin_table_agent-handoff-check) |
| `/diffrail-card-fit:diffrail-card-fit Does the translated title cover the price in this screenshot?` Attach the screenshot. | [Run Chromium checks at ten widths · US$15](https://diffrail-tools-shop.fourthwall.com/products/multilingual-layout-check?utm_source=github&utm_medium=plugin&utm_campaign=diffrail&utm_content=plugin_table_multilingual-layout-check) |
| `/diffrail-cite-swap:diffrail-cite-swap Which source changed from \cite{north,south} to \cite{north,east}?` | [Compare citation counts and selected file hashes · US$12](https://diffrail-tools-shop.fourthwall.com/products/latex-revision-check?utm_source=github&utm_medium=plugin&utm_campaign=diffrail&utm_content=plugin_table_latex-revision-check) |

## Usage

Open a free [handoff](https://github.com/Mannalex2001/diffrail-checks/blob/codex/demos/skills/diffrail-test-receipt/README.md#browser-example), [layout](https://github.com/Mannalex2001/diffrail-checks/blob/codex/demos/skills/diffrail-card-fit/README.md#browser-example) or [citation](https://github.com/Mannalex2001/diffrail-checks/blob/codex/demos/skills/diffrail-cite-swap/README.md#browser-example) walkthrough to see its screenshot and expected result.

### Start in a browser

1. Choose a demo above. For offline use, [download the examples](https://github.com/Mannalex2001/diffrail-checks/archive/refs/heads/codex/demos.zip) and unzip the folder first.
2. Open the file in a browser with JavaScript enabled. Each page works offline on its own, with no account or installation.
3. Change a setting or edit the sample. Reload to start over.

Prefer a terminal? Download [try_handoff.py](agent-handoff-check/try_handoff.py) and run `python3 try_handoff.py` from its folder with Python 3.10 or later. On Windows use `py -3 try_handoff.py`. The same pass matches demo-v18 and goes stale on demo-v19.

## What each check covers

- **[Handoff](agent-handoff-check/README.md)** compares one fictional result against two builds. It never runs tests or approves releases. The Python kit reads your JSON checklist and test record, then exports a Markdown or JSON handoff.
- **[Layout](multilingual-layout-check/README.md)** measures two sample cards at your current width. Fonts and window size affect the result. The full kit uses Node.js 20+ and Playwright to inspect your local grids at ten widths. Initial setup downloads Playwright and Chromium.
- **[LaTeX](latex-revision-check/README.md)** compares distinct keys in plain `\cite{one,two}` commands. The live demo also totals mentions. Comments can count. The Python kit compares folders, locates source lines, counts mentions and checks protected files.

The demos run locally. Shop links open Fourthwall, where the store uses Google Analytics. These links identify the demo or documentation page and product. They never include your inputs or review notes. Use a trusted browser for private text. Review findings before making a release or submission decision.
