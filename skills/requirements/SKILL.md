---
name: requirements
description: Turn an idea, feature request or vague brief into numbered, testable requirements with an agreed scope, saved in docs/engineering/requirements.md. Use this before building any app or multi-part feature, whenever someone describes what they want built, asks for requirements, an SRS, user stories, use cases, acceptance criteria or an MVP scope, or has more features than time. Also use it to check or tidy up existing requirements. Do not use it for a bug fix, a refactor that changes no behaviour, a change to scope that was already agreed (that is change-release), or a one-line change whose result is obvious.
license: MIT
---

# Requirements

Work out what has to be true when the software is finished, in statements someone could check. Mistakes here are cheap to fix now and expensive later, because design, code and tests are all built on them.

## Set the depth

Read `docs/engineering/profile.md` if it exists and follow its level. If it does not, judge the level yourself, say it in one line and carry on. Do not send the user away to set up a profile first.

- **Light:** the problem in a sentence, then 3 to 7 requirements in a table.
- **Standard:** all the steps below, in one file of about two or three pages. If it is longer, defer more or cut the explanation.
- **Full:** the same, plus the extra sections in [references/srs-outline.md](references/srs-outline.md) and a recorded agreement.

If `docs/engineering/templates/` holds a requirements or SRS template, use its headings and order. That is how a user gets their college's or client's format. Treat that folder as private: its contents may belong to someone else, so do not copy them anywhere else, and suggest adding it to `.gitignore` if the repository is public.

## 1. Understand the problem before the features

People usually arrive with a solution. Find the problem behind it first, because a list of features cannot show that something important is missing.

Settle these, from what you have already been told where possible:

- What goes wrong today, for whom, and what it costs them.
- What is causing it. If the cause is outside the software, say so now.
- Who uses the system, and who else is affected by it or can veto it.
- What is inside the system, what is outside it, and what it must connect to.
- Which limits are already fixed: date, budget, platform, tools, rules.

Ask open questions that do not suggest an answer. "What happens today when a student misses the deadline?" finds more than "Do you want deadline reminders?" Ask at most three at a time, starting with the one whose answer changes the most. When the user cannot answer or wants to move on, write a sensible assumption, mark it as an assumption and continue.

## 2. Write the requirements

Copy [assets/requirements-template.md](assets/requirements-template.md). Give each requirement a permanent ID: `REQ-001` for behaviour and `NFR-001` for qualities, or the style in the profile. Never reuse or renumber an ID, because designs, tests and commits will point to it.

Each one needs:

- **One result**, written as what the user or system can do. Split it if it contains "and" joining two results.
- **Acceptance checks** that a stranger could answer yes or no. Include what happens when things go wrong, not only when they go right.
- **A source:** who asked for it or which rule demands it. If you added it yourself, say `Suggested`, so nobody mistakes your idea for the user's.
- **A priority and a status.** New requirements start as `Proposed`.

Describe what is needed, not how to build it. "Stored in PostgreSQL" is a design decision unless someone outside the team has imposed it, in which case list it as a constraint.

**Example**

Vague: *The app should have good search.*

> **REQ-014: Find a book by part of its title**
> - The results include every book whose title contains the typed text, ignoring upper and lower case.
> - If nothing matches, the page says so and keeps the typed text.
>
> **NFR-003: Search feels immediate**
> - With 10,000 books, 95 of 100 searches show results within 1 second on the target phone.

For anything with several steps, write a short use case: the normal path, the other valid paths, and what can go wrong at each step. The tests will come straight from these paths.

## 3. Ask about the qualities people forget

Go through these and keep only the ones that matter here. Put a number on each one you keep. If nobody knows the number, propose one and mark it as an assumption.

| Quality | Question |
| --- | --- |
| Ease of use | How quickly should a new user finish the main task? Which accessibility needs apply? |
| Reliability | How long can it be down? What must never be lost? |
| Performance | How many users or records, and how fast? |
| Security and privacy | Who must not see or change what? What must be deleted, and when? |
| Upkeep | Who will maintain it, and what is likely to change? |

## 4. Agree the scope

There is almost always more wanted than there is time for. Decide it openly now instead of silently at the deadline.

1. The user, or whoever speaks for the users, sets each priority: High, Medium or Low. Suggest priorities if asked, but do not decide them. If more than about half are High, the list does not help anyone choose; ask which ones the first version could survive without.
2. Add a rough effort and risk to each, also High, Medium or Low. Finer estimates at this stage are guesswork.
3. Compare the total with the time available. Leave slack; things will go wrong.
4. Draw the line. Set everything below it to `Deferred`, with a note on when to look again. Deferring keeps an idea; deleting loses it.

If the High items alone do not fit, say so plainly and offer choices: fewer features, a later date or more help. Adding people to a late project usually slows it down first.

## 5. Check before handing over

Review the list using [references/quality-check.md](references/quality-check.md). Fix what you can and list the rest under **Open questions**. Reviewing a page of text now is far cheaper than finding the same mistake in code.

Then show the user a summary: how many requirements, what is in, what is deferred, which assumptions you made, and the questions still open. Ask them to agree the scope. Set items to `Agreed` only after they say yes, and record the date. At Full, record who agreed.

Once the scope is agreed, the usual next step is `design`, or `plan-measure` if the question is whether it fits the time.

## When something agreed changes

Changes are normal. Unnoticed changes are the problem. Use the `change-release` skill if it is available. Otherwise:

1. Search the project for the requirement's ID to see which designs, code and tests it touches.
2. Tell the user what the change affects and what it displaces, since the time has to come from somewhere.
3. Once they agree, update the requirement, keep its ID, and add a line to **Changes** with the date and reason.

## Status words

`Proposed`, `Agreed`, `Done`, `Deferred`, `Dropped`. Use these exactly, because the `test-quality` skill's traceability check reads them.

If the user skips a step here, note it under **Skipped steps** in the profile, if there is one, and move on.
