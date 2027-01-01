---
name: change-release
description: Control changes to something already agreed, and release a version safely. Works out what a change affects, records the decision, and covers version numbers, baselines, branching, release checks, change logs, rollback and emergency fixes. Use this when someone wants to change agreed scope, a public API or a live database, asks what a change will affect, is preparing, tagging, deploying, publishing or submitting a version, asks about versioning, configuration management or an SCM plan, or needs an urgent fix to live software. Do not use it for an ordinary commit, a git command question or a merge conflict.
license: MIT
---

# Change and release

Always be able to answer three questions: what exactly is in this version, why did it change, and how do we get back? Version control stores the history, but only a little care makes that history answer the questions.

## Set the depth

Read `docs/engineering/` if it exists, the existing tags and change log, and how the project is deployed now. Without a profile, judge the level yourself.

- **Light:** a tag and one line in the change log.
- **Standard:** a row in the **Changes** table of `requirements.md` for each change, a change log, and the release steps below.
- **Full:** `changes.md`, plus named approval, a baseline and a release audit. See [references/configuration-plan.md](references/configuration-plan.md).

Then go to the part that fits: **A** for a change, **B** for a release, **C** for an emergency.

## A. Change something agreed

This is for changes to agreed requirements, a published interface, stored data or a baseline. Ordinary work inside the agreed scope only needs a commit.

1. **Say what is changing and why,** in the words of the person asking.
2. **Find what it touches.** Search for the requirement ID, and also for the rule itself: its number, wording and the name of the constant. The same rule often sits in a second requirement, a message or a test that does not carry the ID. Then follow the connections: design, code, tests, stored data, interfaces that others use, documents, and work in progress. Separate what you confirmed from what you suspect.
3. **Weigh it:** effort, risk, what it delays, who will notice, and what happens if it is not done.
4. **Offer the choice:** do it now, later, in a smaller form, or not at all. Whoever is named in the profile decides. On a solo project that is the user, and the pause to think is the benefit.
5. **Record it,** including refusals. At Full, use [assets/changes-template.md](assets/changes-template.md). A recorded "no" stops the same discussion next month.
6. **Follow it through.** Update the requirement, design and tests in the same piece of work, and refer to the requirement or change ID in the commit. Change the test first and watch it fail; that shows the test really covers the rule.

## B. Release a version

1. **Decide what is in it.** Compare with the last release and list the changes. Anything unexpected needs an explanation before going further.
2. **Choose the number.** With semantic versioning, a change that breaks existing users raises the first number, a compatible addition the second, and a compatible fix the third. If the project uses another scheme, keep to it.
3. **Check it is ready.** Use the finishing check in `test-quality`: tests run on this exact version, no serious defect open, known gaps written down.
4. **Check it can be rebuilt.** Dependencies are locked, settings are documented, no secrets are included, and it installs in a clean place using only the instructions.
5. **Prepare the way back.** Write the steps to return to the previous version, and what happens to data created in between. Schema changes usually make this the difficult part. Decide in advance what would trigger going back.
6. **Write the change log for users:** added, changed, fixed, removed, security, and anything they need to do. Commit messages are not a change log.
7. **Ask, then release.** Tagging, publishing, deploying, and changing live data affect other people and may not be reversible. Show the user the version, the target and the way back, and wait for a clear yes. Prefer a small group or a test environment first.
8. **Watch it.** Try the main path on the released version and look at the errors. Record the version, date and result.

A course submission is a release too: check the required file names and formats, open the exact file that will be handed in, and tag that commit.

## C. Emergency fix

When people are being harmed right now, go faster but do not lose track.

1. **Stop the harm first.** Going back to the last good version is usually quicker and safer than a new fix.
2. If a fix is needed, make the smallest one, starting from the released version and not from half-finished work.
3. Test the fix and the main path. Get the same clear yes before releasing.
4. **Within a day or two,** do what was skipped: record the change, bring the fix into the main branch, add a test that would have caught it, and find the cause.

Skipping the record is acceptable during an emergency. Leaving it out afterwards is how the same fault returns in the next release.

If the user skips a step, note it under **Skipped steps** in the profile, if there is one, and carry on. The exception is the clear yes before anything is published, deployed or deleted.
