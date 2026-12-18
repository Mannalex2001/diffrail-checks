# DiffRail Test Receipt

Check whether a recorded test pass applies to the build you are about to hand over.

## Try a case

> The checkout.total test passed on immutable build 18. We are handing over build 19 with the same browser and configuration. Does that pass cover the handoff?

Expect a stale result. A passing run on the earlier build is useful history. The new build still needs a matching run.

This check compares one named test with the supplied target build. It never runs a test or approves a release.

[Try the free browser example](https://mannalex2001.github.io/diffrail-checks/agent-handoff-check/) with sample data. No account or installation needed.

## Optional command-line tool

Compare a JSON checklist with a test record and export a Markdown or JSON handoff with [Agent Handoff Check · US$12](https://diffrail-tools-shop.fourthwall.com/products/agent-handoff-check?utm_source=github&utm_medium=skill_readme&utm_campaign=diffrail&utm_content=diffrail-test-receipt). This is a separate one-time purchase. The plugin below stays free.

## Install in Claude Code

Use a current version of Claude Code. Add the marketplace once, then install this free plugin.

```sh
claude plugin marketplace add Mannalex2001/diffrail-checks
claude plugin install diffrail-test-receipt@diffrail-checks
```

Start a fresh session and ask Claude to review the example above. See the [skill instructions](SKILL.md).

This plugin contains text instructions. No hooks or external services are bundled. Your selected AI provider handles any content you give it. [Usage terms](LICENSE).
