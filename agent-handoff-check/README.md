# Agent Handoff Check · Free demo

A teammate leaves a passing test result. The next build arrives. Does the pass still cover the code you are handing over?

## Which build passed?

Choose **New build**, open **Review note** and save the fictional JSON. A pass on demo-v18 stays attached to that build. The target demo-v19 still needs a run.

| Scenario | receipt.build | receipt.outcome | coverage | targetOutcome |
| --- | --- | --- | --- | --- |
| New build | demo-v18 | PASS | STALE | UNKNOWN |
| Fresh pass | demo-v19 | PASS | MATCH | PASS |
| Missing receipt | null | UNKNOWN | MISSING | UNKNOWN |

The file describes the selected example only. There is no original receipt file to authenticate. The demo runs offline and never executes a test.

## Try it in your browser

Download [index.html](index.html) and open it locally with JavaScript enabled. Pick a scenario, or change the current build and test receipt independently. The result updates immediately.

| Scenario | Current build | Receipt for `checkout.total` | Result |
| --- | --- | --- | --- |
| New build | demo-v19 | Passed on demo-v18 | STALE |
| Fresh pass | demo-v19 | Passed on demo-v19 | MATCH |
| Missing receipt | demo-v19 | None | MISSING |

Open **Review note** to see the filename before saving. The target tells you where to rerun the check.

- `checkout.total_target-v19_pass-v18_STALE.txt` means rerun on demo-v19.
- `checkout.total_target-v18_pass-v19_STALE.txt` means rerun on demo-v18.

Saving the same case twice may add a browser suffix. A missing receipt means you have no record to review. The test itself may still have run.

## Try it in a terminal

Download [try_handoff.py](try_handoff.py) and open a terminal in its folder. Use Python 3.10 or later. On Windows, replace `python3` with `py -3`.

```sh
python3 try_handoff.py
```

The terminal demo keeps the demo-v18 receipt fixed. It prints `MATCH` for demo-v18 and `STALE` for demo-v19, then exits with status 0. Add `--current demo-v18` or `--current demo-v19` to check one build. The stale case alone exits with status 1.

## Use your own checklist

Both demos run offline with one fictional check and two builds. They never read a repository, run tests or approve a release.

[Agent Handoff Check · US$12](https://diffrail-tools-shop.fourthwall.com/products/agent-handoff-check?utm_source=github&utm_medium=readme&utm_campaign=diffrail&utm_content=demo_docs_agent-handoff-check) reads your checklist and test record from two JSON files. It checks exact revision IDs, flags skipped or missing results and lists the checks to rerun in Markdown or JSON. The kit includes a coding-agent skill, editable templates, three worked examples and a test suite.

[See all three demos](../README.md)
