# DiffRail Tools · Free demos

Can you trust a test result after a rebuild? Does a translated label still fit? Did a citation vanish during editing? Try each check in your browser with a fictional example.

| Free demo | Try this | Full kit |
| --- | --- | --- |
| [Agent Handoff Check](https://mannalex2001.github.io/diffrail-checks/agent-handoff-check/) | Switch from **New build** to **Fresh pass**. The receipt changes from `STALE` to `MATCH`. | [US$12 · View kit](https://diffrail-tools-shop.fourthwall.com/products/agent-handoff-check) |
| [Multilingual Layout Check](https://mannalex2001.github.io/diffrail-checks/multilingual-layout-check/) | Select **Long code**. Compare the clipped pixels in the single line with the wrapping card. | [US$15 · View kit](https://diffrail-tools-shop.fourthwall.com/products/multilingual-layout-check) |
| [LaTeX Revision Check](https://mannalex2001.github.io/diffrail-checks/latex-revision-check/) | Select **Compare keys**. Both excerpts have two keys, yet `cloud2024` disappears and `drift2026` appears. | [US$12 · View kit](https://diffrail-tools-shop.fourthwall.com/products/latex-revision-check) |

## Full tools

These demos are free. We also sell [the three command-line tools together for US$29](https://diffrail-tools-shop.fourthwall.com/products/diffrail-toolkit) or separately at the prices above. Each full download includes test cases, examples, instructions and an optional coding-agent skill. No AI subscription required.

## Start in a browser

1. Choose a demo above. For offline use, [download the examples](https://github.com/Mannalex2001/diffrail-checks/archive/refs/heads/codex/demos.zip) and unzip the folder first.
2. Open the file in a browser with JavaScript enabled. Each page works offline on its own, with no account or installation.
3. Change a setting or edit the sample. Reload to start over.

Prefer a terminal? Download [try_handoff.py](agent-handoff-check/try_handoff.py) and run `python3 try_handoff.py` from its folder with Python 3.10 or later. On Windows use `py -3 try_handoff.py`. The same pass matches demo-v18 and goes stale on demo-v19.

## What each check covers

- **[Handoff](agent-handoff-check/README.md)** compares one fictional result against two builds. It never runs tests or approves releases. The Python kit reads your JSON checklist and test record, then exports a Markdown or JSON handoff.
- **[Layout](multilingual-layout-check/README.md)** measures two sample cards at your current width. Fonts and window size affect the result. The full kit uses Node.js 20+ and Playwright to inspect your local grids at ten widths. Initial setup downloads Playwright and Chromium.
- **[LaTeX](latex-revision-check/README.md)** compares distinct keys in plain `\cite{one,two}` commands. Comments can count and repeated mentions collapse into one key. The Python kit compares folders, locates source lines, counts mentions and checks protected files.

The demos run locally. Use a trusted browser for private text. Review findings before making a release or submission decision.
