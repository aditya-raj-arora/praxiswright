---
name: build
description: Set up and order the coding of an agreed design so that the parts fit together, and keep the codebase consistent as it grows. Covers coding conventions, project layout, choosing dependencies, error handling and logging, the order to build and join parts, and what counts as done for each piece. Use this when someone is about to start coding a planned project or a feature with several parts, asks what to build first, how to lay out a repository, which library to pick, or how a team should keep code consistent. Do not use it for an ordinary coding request, a single function, a bug fix or a code review.
license: MIT
---

# Build

Turn a design into working software in an order that shows problems early. Two parts that each work alone and fail together is the classic late surprise, so join them early and often.

Stay out of the way: once the plan is clear, write code. For test-driven development, debugging or code review, use those skills if they are installed.

## Set the depth

Read `docs/engineering/` if it exists, and the existing code. The conventions already in use win over any preference of yours. Without a profile, judge the level yourself.

- **Light:** choose the first working slice and start.
- **Standard:** the steps below, with the choices recorded in a few lines in `profile.md`.
- **Full:** the same, plus a review before each merge and automatic checks that must pass.

## 1. Settle the conventions once

Let tools decide what they can: a formatter, a linter and type checks with their usual settings, run automatically before code is merged. Then agree only what tools cannot check:

- where each kind of code goes, following the parts in `design.md`;
- how things are named, using the words from the requirements;
- how errors are handled (step 4);
- how changes are made: small branches, clear commit messages, and who reviews.

Someone new should be able to install, run and test the project by following the README. Try it in a clean folder.

## 2. Choose dependencies with care

Each one is code you did not write and will have to keep up to date. Before adding one, check:

- Is it needed, or would twenty lines of your own do?
- Is it maintained, with recent releases and answered issues?
- Does its licence allow what this project plans to do?
- How much else does it bring with it, and does it have known security problems?
- Is the name exactly right? Similar names are used to spread malicious packages.

Look up the current version and its documentation instead of relying on memory. Commit the lock file. Keep a dependency that might be replaced behind one module of your own.

## 3. Build in thin slices

1. **First, the thinnest path through everything:** one simple action that goes from the screen to storage and back, and is deployed if the project will be deployed. It proves that the parts connect.
2. **Then the riskiest requirement,** while there is still time to change the plan.
3. **Then the rest by priority,** each slice being something a user could see or a test could check.

Join each slice to the main branch as soon as it works, at least every day or two when several people are working. Use a stand-in for a part that does not exist yet, and write down what the real one must do.

If the code has to differ from the design, that is normal. Update `design.md` in the same change, so the two do not drift apart.

## 4. Handle failure on purpose

- Check input where it enters. Inside, trust what has been checked.
- Falling back to a default is fine for showing something, and dangerous for changing something. If a date cannot be read, a page may show today, but a booking must be refused.
- Catch an error only where something useful can be done about it. Otherwise let it travel up. An empty catch hides a bug until it is expensive.
- Give users a plain message, and developers the details in the log with enough to trace what happened. Keep passwords, tokens and personal data out of both.
- Clean up files, connections and locks, including when something fails.
- Keep settings out of the code, and stop at start-up with a clear message if one is missing.

## 5. Keep it readable

Write for the next person. Prefer clear names and short functions to comments that explain unclear code. Use comments for why, not what. Remove dead code; version control remembers it. Wait for the third repetition before creating a shared abstraction, because the wrong one is harder to undo than a copy.

When you take a shortcut on purpose, say so and record it with the reason and what it will cost later.

## 6. Finish each piece

A slice is done when it meets the acceptance checks for its requirement, including the failure cases; its tests pass; the requirement ID is named in a test or the main entry point; the formatter, linter and type checks are clean; and any document it made wrong has been corrected.

When all the slices are done, use `test-quality` for the finishing check. If the user skips a step, note it under **Skipped steps** in the profile, if there is one, and carry on.
