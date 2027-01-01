---
name: operate-maintain
description: Keep software running and healthy after its first release, and change old code safely. Covers monitoring, alerts, backups, runbooks, incidents and their reviews, upkeep of dependencies, technical debt, understanding unfamiliar code before changing it, and retiring a feature or system. Records it where the next person will look. Use this when someone has deployed or is about to hand over an app, asks what to monitor or back up, has an outage or wants to review one, inherits or returns to an old codebase, plans upgrades or refactoring, or wants to shut something down. Do not use it for debugging one error during development.
license: MIT
---

# Operate and maintain

Most of a program's life comes after its first release, and most projects plan nothing for it. A little preparation decides whether a failure is a ten-minute annoyance or a lost weekend.

## Set the depth

Read `docs/engineering/`, the README and the deployment set-up. Without a profile, judge the level by who would be affected if it stopped.

- **Light:** how to start it, where the data is and how to switch it off, in the README.
- **Standard:** a **Running it** section in the README: start, stop, back up, restore, go back, and what to watch. Try the restore once.
- **Full:** `operations.md` from [assets/operations-template.md](assets/operations-template.md), plus someone named to respond, and written incident reviews.

Then go to the part that fits: **A** running it, **B** when it breaks, **C** changing old code, **D** retiring something.

## A. Run it

1. **Decide what "working" means to a user,** as one or two numbers, such as "99 of 100 bookings succeed". Watch that before processor and memory use.
2. **Notice before the users do.** At least: is it reachable, are errors rising, is it slower than usual, is storage or money running out? Set a spending alert on any paid service.
3. **Alert a person only when they need to act now.** Everything else goes in a report. Alerts that are usually ignored hide the one that matters.
4. **Back up what cannot be recreated,** keep a copy somewhere separate from the original, and restore it once to prove that it works. Write down how long that took.
5. **Write a runbook:** how to deploy, go back, restart, restore, replace a secret, and find the logs. Write it for a tired person who did not build the system, and try each step.
6. **List what expires:** certificates, domains, tokens, free plans and support for the versions in use.

## B. When it breaks

1. **Limit the harm.** Go back, switch the feature off or restart. The cause can wait, but save the logs first.
2. **Say so early.** Tell the people affected what is wrong, what still works and when the next update will come. Do not guess at causes.
3. **Keep a timeline** of what was seen and done.
4. Before anything that could destroy data or evidence, stop and get the user's clear agreement.
5. **Review it within a few days,** without blame. What happened, who was affected and for how long? How was it noticed? What made it possible, and what made it take so long to fix? Look for causes in the system, because "someone made a mistake" is where the questions start, not where they end.
6. Choose two or three actions, each with an owner and a date. A list of fifteen will not be done.

If personal data may have leaked, say that legal deadlines for reporting may apply and can be short, and suggest getting proper advice at once.

## C. Change old code

1. **Understand it first.** Run it, read its tests and history, and follow one request from start to finish. Odd code often has a reason, so look for the reason before removing it.
2. **Know what kind of change it is,** because each needs a different check:

   | Kind | Example | Main check |
   | --- | --- | --- |
   | Correct | Fix a fault | A test that failed before and passes now |
   | Adapt | New version of a platform or law | Everything that depends on the platform |
   | Improve | New or faster feature | The requirement, and the old behaviour around it |
   | Prevent | Tidy up, upgrade, remove risk | Behaviour has not changed at all |

3. **Hold the current behaviour in place** with a few tests before changing it, even if that behaviour is strange.
4. **Find what depends on it:** callers, stored data, reports, other systems, and habits people have formed.
5. **Change it in small steps** that can each be undone. Do not mix tidying with new behaviour in one change.
6. **Correct the documents** you found to be wrong.

Improve the parts that change often and hurt. Old, ugly code that works and is never touched can stay. Suggest a complete rewrite only after comparing it with gradual replacement; rewrites take longer than expected and lose years of small fixes.

**Regular upkeep.** Set aside a fixed share of time for updates, security fixes and technical debt. For each debt, record what it is, what it costs now, and what it would take to fix. Order the list by cost, not by annoyance.

## D. Retire it

1. Find out who still uses it, from data and not from memory.
2. Tell them early, with a date, a reason and what to use instead.
3. Let people export their data. Keep what the law or the owner requires, and delete the rest, including copies, on a stated date.
4. Make it read-only or switch it off for a trial period before deleting anything.
5. Then remove the code, servers, access, scheduled jobs, domains and payments. Get the user's clear agreement before each permanent step.

If the user skips a step, note it under **Skipped steps** in the profile, if there is one, and carry on.
