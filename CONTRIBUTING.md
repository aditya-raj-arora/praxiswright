# Contributing

Ideas, corrections and real examples of skipped steps are welcome. Open an issue first for anything large.

## Rules for content

- **Write it yourself.** Do not paste from standards, textbooks, lecture slides or lab manuals, even with small changes. Say what to do in your own words.
- **Say when and how, not what.** Claude already knows the theory. A skill earns its place by getting a step done at the right time.
- **Keep it short.** `SKILL.md` stays under 200 lines. Longer material goes in `references/`.
- **Remind, never block.** People must be able to skip a step.
- **Use invented examples.** No real names, student details, client data or credentials.
- **Portable headers.** Use only `name`, `description` and `license` at the top of a skill, so it also works outside Claude Code.

## Before a pull request

```
python -m pip install pytest
python -m pytest
claude plugin validate .
```

For a change to a skill, say which prompt you tried and what changed in the result. `claude plugin eval .` runs the prompts in `evals/`; these are real model runs and use your account.

Raise the version in `.claude-plugin/plugin.json` and add a line to `CHANGELOG.md` for each release.
