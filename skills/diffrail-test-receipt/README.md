# DiffRail Test Receipt

Check whether a recorded test pass applies to the build you are about to hand over.

## Usage

> The checkout.total test passed on immutable build 18. We are handing over build 19 with the same browser and configuration. Does that pass cover the handoff?

Expect a stale result. A passing run on the earlier build is useful history. The new build still needs a matching run.

This check compares one named test with the supplied target build. It never runs a test or approves a release.

[Try the free browser example](https://mannalex2001.github.io/diffrail-checks/agent-handoff-check/) with sample data. No account or installation needed.

### Browser example

Compare **New build**, **Fresh pass** and **Missing receipt**. The last case means we have no record. The test may still have run. Open **Review note** to preview or save the result as text.

![Build 19 needs a new checkout test because the receipt covers build 18.](https://raw.githubusercontent.com/Mannalex2001/diffrail-checks/codex/demos/screenshots/agent-handoff-check.png)

For a real handoff, use an immutable build ID. Keep the test suite version, configuration and run date alongside the receipt. Separate skipped checks from missing records. The command-line kit compares the supplied revision IDs and check results. It cannot authenticate the build or determine when a test ran.

[Read the Skillstore listing](https://skillstore.io/skills/mannalex2001-diffrail-test-receipt) or [get the free offline exercises](https://github.com/Mannalex2001/diffrail-checks/releases/latest). The attached ZIP includes a blank review card for this example.

## Worked example

**Which build needs the rerun?**

Two files both say `STALE`. Read the target first. For `target-v19_pass-v18`, repeat `checkout.total` on demo-v19. For `target-v18_pass-v19`, repeat it on demo-v18. A newer pass alone cannot cover a rollback. The free example lets you save both notes without running a test.

## Optional command-line tool

Compare a JSON checklist with a test record and export a Markdown or JSON handoff with [Agent Handoff Check · US$12](https://diffrail-tools-shop.fourthwall.com/products/agent-handoff-check?utm_source=github&utm_medium=skill_readme&utm_campaign=diffrail&utm_content=cards_diffrail-test-receipt). This is a separate one-time purchase. The plugin below stays free.

For two checks, individual kits cost US$24 or US$27. For all three, the [US$29 toolkit](https://diffrail-tools-shop.fourthwall.com/products/diffrail-toolkit?utm_source=github&utm_medium=skill_readme&utm_campaign=diffrail&utm_content=all_from_test-receipt) includes handoff, layout and citation checks. It saves US$10 over buying all three separately.

## Install just this skill

Read [the skill instructions](SKILL.md) first. With Node.js and npm, run the command below in your project and choose your agent. If you use the Claude Code plugin below, skip this step.

```sh
npx skills add Mannalex2001/diffrail-checks --skill diffrail-test-receipt
```

The Skills CLI collects [installation telemetry](https://skills.sh/docs/cli) by default. The browser example works without an installation.

## Install in Claude Code

Use a current version of Claude Code. Add the marketplace once, then install this free plugin.

```sh
claude plugin marketplace add Mannalex2001/diffrail-checks
claude plugin install diffrail-test-receipt@diffrail-checks
```

Start a fresh session and ask Claude to review the example above. See the [skill instructions](SKILL.md).

This plugin contains text instructions. No hooks or external services are bundled. Your selected AI provider handles any content you give it. [Usage terms](LICENSE).

[Share feedback on this example](https://github.com/Mannalex2001/diffrail-checks/issues/new?title=Agent%20Handoff%20example%20feedback). GitHub issues are public. Use fictional examples and leave out private text, code and account details.
