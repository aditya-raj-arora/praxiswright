# Changelog

## 0.5.0

Changes from trying model checking and random-step testing on the pilot app.

- `design` can now check every order of steps, by hand or with a model checker, and includes a small TLA+ example. On the pilot this found that the limit of 5 wrong passwords did not hold when many were sent at once. 67 tests and a mutation run had missed it.
- `security-network` and `data` name the same mistake: reading a count, then acting on it later.
- `test-quality` adds two techniques: random steps against a simple model, and testing limits with requests sent together.

## 0.4.0

Changes from running a mutation tool on the pilot app and on this plugin's own script.

- The finishing check now uses a mutation tool where one suits, and says how to sort the results and what such tools skip.
- Test design asks for one successful test of each main action through the real page, API or command. The pilot had 41 passing tests and none of them did this.
- Fixed in the traceability check: requirements inside a nested example block were counted as real, and a group row in a table made it lose the column names, so deferred items were reported as gaps.
- The script now has 53 tests instead of 20.

## 0.3.1

Changes from 14 test prompts, each run with and without the skills.

- Light level now means one file. A weekend script had been given two.
- `requirements` asks for a real choice when most items are marked High, and aims for two or three pages.
- Fixed: the traceability check reported a duplicate when a summary table and headings described the same requirement.

## 0.3.0

Changes from the first pilot, a small room booking app built with all 11 skills.

- Standard level now keeps to three short files plus the README. The pilot produced nine documents for 413 lines of code.
- The finishing check looks for promises that were never tested, and checks that the tests can fail.
- Looking for the effects of a change now includes the rule itself, not only the requirement ID.
- `build` warns against falling back to a default when something is being changed.
- Fixed: the traceability check reported qualities such as speed as missing code.

## 0.2.0

- Added `design`, `data`, `interface`, `security-network`, `build`, `change-release`, `operate-maintain` and `plan-measure`.
- Changes to agreed scope are now handled by `change-release` instead of `requirements`.
- Fixed: the traceability check asked for a design for every requirement when only `threats.md` existed.

## 0.1.0

First version: the `start`, `requirements` and `test-quality` skills, and the traceability check.
