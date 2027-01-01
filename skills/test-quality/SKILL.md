---
name: test-quality
description: Plan tests properly and check whether work is really finished. Derives test cases from requirements using techniques such as boundary values, decision tables, state transitions and pairwise combinations, reviews requirements or designs before coding, checks that every requirement has code and a test, and writes test plans, defect reports and summary reports when they are needed. Use this whenever someone asks what to test, wants test cases, a test plan, a test matrix, a traceability matrix, exit criteria, a bug or incident report or a test summary, asks "is this done?" or "is it ready to submit or release?", or says a project or large feature is finished. Do not use it to fix a failing test or debug an error, or to write one unit test for a function they have pointed at.
license: MIT
---

# Test and quality

Choose tests for a reason, and base "finished" on evidence. Two habits cause most trouble: testing only the path the author had in mind, and calling something done because it ran once.

## Set the depth

Read `docs/engineering/profile.md` for the level and `docs/engineering/requirements.md` for what was agreed. If neither exists, work from what the user has told you and the code, and say what you assumed was intended. Offer to write requirements, but do the testing work they asked for now.

- **Light:** a short list of cases under a **Tests** heading in `requirements.md`.
- **Standard:** the tests themselves, each naming its requirement, and the finishing check. Write a separate plan or report only if someone will read it, for example because a course asks for one.
- **Full:** `test-plan.md`, `test-report.md` and the other documents in [references/test-documents.md](references/test-documents.md).

If `docs/engineering/templates/` holds a test plan or report template, use its headings and order. Treat that folder as private and do not copy its contents elsewhere.

Then go to the part that fits the request:

| The user wants | Go to |
| --- | --- |
| Requirements or a design looked over | A. Review before coding |
| To know what to test, or a set of cases | B. Design the tests |
| To know if it is finished or ready | C. Finishing check |
| A report on what happened | D. Report |

## A. Review before coding

Reading finds mistakes that running cannot, and finds them before anything depends on them.

1. State what you are reviewing and what you are checking it against. A design is checked against the requirements, and requirements against the problem.
2. Read it once for each question: What is missing? What contradicts something else? What could be read two ways? What happens when this fails?
3. List each finding with its location, why it matters and how serious it is. Separate defects from matters of taste.
4. Leave the decision to the author. After changes, look again at only what changed.

For source code, use a code review skill if one is installed.

## B. Design the tests

1. **Take each agreed requirement** and turn every acceptance check into at least one case. Cover the normal path, each other valid path, and each way it can go wrong.
2. **Pick a technique** that suits the input. [references/techniques.md](references/techniques.md) has a worked example of each.

   | What you are facing | Technique |
   | --- | --- |
   | A range, length, count or date | Groups of equivalent values, plus the values at each edge |
   | Several conditions that decide the result together | Decision table |
   | Something with stages, such as an order or a login | State transitions, including moves that must be refused |
   | Many independent settings, such as browser, role and language | Pairwise combinations |
   | Complicated branching inside one function | Branch or path coverage |
   | Rules, dates and stages that affect each other | Random steps against a simple model |
   | A limit, or something only one person may have | Many requests at the same moment |
   | Tests that all pass and you doubt they would catch anything | Mutation: break the code on purpose and see if a test fails |

3. **Add what experience suggests:** empty, null, duplicate, very long, far too large, an impossible date, wrong type, no permission, double click, lost connection, two users at once, non-English text.
4. **Do not forget the qualities.** Each `NFR` needs a measurement, the conditions, and the number that counts as a pass.
5. **Order by risk:** how likely it is to break, times how much that would hurt. If time runs out, the important cases have been run.
6. **Choose where each one runs.** Prefer the fastest place that can catch the problem: a unit test for logic, an integration test where parts meet, and only a few through the whole interface. But have at least one test for each main action that succeeds through the real page, API or command, and then checks what was stored and for whom. Tests of the inner functions, and of refusals, all pass when that path is broken.

Write each case with an ID, the requirement it covers, the starting state, the action or input, and the expected result. The expected result comes from the requirement. Copying it from what the code does now only proves that the code does what it does.

Name the requirement in the test, in its name or a comment (`# REQ-014`), so the link can be checked. Follow the project's existing test framework and any tool rules in the profile. For writing tests before code, use a test-driven development skill if one is installed.

At Full, agree the **exit criteria** before testing starts, while nobody is under pressure to pass. For example: every High requirement has a passing test, no serious defect is open, and the measured qualities meet their numbers.

## C. Finishing check

Do this before saying that a project, release or large feature is finished.

1. **Check the links.** Run the script from this skill's folder against the project:

   ```
   python scripts/trace_check.py --root <project folder>
   ```

   Use `python3` if `python` is not found. Add `--prefix BR` for other ID styles, or `--requirements <file>` if the file is elsewhere. It only reads files. It lists requirements that no design, code or test names, IDs nobody defined, and links to missing files. If you cannot run it, search for each ID yourself.

   A missing link may mean missing work or only a missing label. Look before reporting which. Add a missing label only where the code really does implement the requirement.

2. **Run the tests now** and read the output. A result from yesterday, or from before the last change, does not count.
3. **Try the main path yourself** the way a user would, where that is possible.
4. **Compare with the exit criteria,** or with the example above if none were set.
5. **Look for untested promises.** Read the threats, the data rules in the profile and the design decisions. Each promise, such as "deleted after 90 days" or "the cookie is protected", needs a test or an honest "not checked". These are easy to miss because they often have no requirement ID.
6. **Make sure the checks can fail.** Use a mutation tool on the code that changed, following [Mutation](references/techniques.md#mutation). It finds gaps that nobody thought of, which faults you choose yourself will not. Work on a copy, and ask before installing anything. If no tool suits, or at Light, break two or three important rules by hand instead. Report what was caught, what was not, and what the tool did not touch.
7. **Bring back the skipped steps.** List each row under **Skipped steps** in the profile and say whether it still matters.
8. **Give a verdict:** finished, finished with known gaps, or not finished. Put the evidence next to it and separate what you ran, what you only read, and what you could not check. Set requirements to `Done` only when their acceptance checks have passed.

Report failures as failures. If you could not run something, say so; never write a result for a test that was not run.

If the verdict is good and a version is going out, continue with `change-release`.

## D. Report

For each defect, record: ID, requirement, steps to reproduce, expected and actual result, environment, severity, priority and status. Severity is how much damage it does. Priority is how soon to fix it. A spelling mistake in the product's name can be low severity and high priority.

For serious or repeated defects, find the cause as well as the symptom. Keep asking what allowed it until you reach something the team can change, then ask where else the same cause could be hiding. Record the cause and add a test that would have caught it.

A summary report says what was tested and what was not, the results, the defects still open, and what you recommend. Pass percentages alone mislead: 95% passed is bad news if the other 5% is payment. Use the formats in [references/test-documents.md](references/test-documents.md).
