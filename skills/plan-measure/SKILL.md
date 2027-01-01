---
name: plan-measure
description: Plan and track a software project with honest estimates, a risk list, costs and a few useful measurements. Covers breaking work down, three-point estimates, dependencies and the critical path, sprint planning, risk exposure, build or buy, running costs, velocity, earned value, choosing metrics and lessons learned. Use this when someone asks how long software will take, whether a deadline is realistic, what to do first, how to plan a sprint or semester project, whether something is worth building or buying, which metrics to track, why a project is late, or wants a retrospective. Do not use it for personal to-do lists, non-software planning or analysing business data.
license: MIT
---

# Plan and measure

A plan is a way of finding out early that something will not fit. It is not a promise, and being wrong is normal. Hiding it is what hurts.

## Set the depth

Read `profile.md` and `requirements.md` in `docs/engineering/` if they exist, and the history of similar work if there is any. Without a profile, judge the level yourself.

- **Light:** a short ordered list and one date.
- **Standard:** a short **Plan** section in `profile.md`: the pieces with ranges, the key dates and the risks. Add to the risk list already there instead of starting a second one.
- **Full:** `plan.md` from [assets/plan-template.md](assets/plan-template.md), plus the critical path, regular progress figures and named owners.

If `docs/engineering/templates/` holds a plan template, follow its headings and keep its contents private.

## 1. Break the work down

Start from the agreed requirements, not from a guess at the tasks. Split each one until every piece has a visible result and takes between half a day and three days. Then add the work people forget: setting up, learning, joining parts together, testing, fixing, deploying, documents, reviews and the presentation.

## 2. Estimate as a range

- Compare with something similar that is finished. Real history beats careful thinking.
- For each piece, give a best, likely and worst case. [references/calculations.md](references/calculations.md) shows how to combine them.
- Count the hours really available. A student with lectures, or a developer with meetings, rarely has more than a few focused hours a day.
- Give the answer as a range, with the reason: "3 to 5 weeks; the unknown part is the payment provider."
- If nobody can estimate a piece, do a short experiment first and estimate afterwards.

Do not shrink an estimate because someone wants a smaller number. Change the scope, the date or the people instead, and show what each option gives.

If you are estimating for the user's own work, base it on their pace, not on how fast you can write code.

## 3. Put it in order

Note what each piece has to wait for. The longest chain of waiting pieces sets the earliest finish, so watch those pieces most closely. Do the risky and the blocking pieces early. Leave slack before each fixed date and not only at the end.

For short iterations, plan only the next one in detail. Choose a goal, take in no more than was really finished last time, and keep the rest as an ordered list.

## 4. Keep a risk list

A risk is something that might happen. If it already has, it is a problem and needs action now.

For each of the top five: what could happen, what would cause it, how likely it is and how much damage it would do (High, Medium or Low, or numbers if you have them). Then choose: avoid it, make it less likely, prepare for it, or accept it. Write the first sign that it is starting, and who is watching. Look at the list again every week or iteration.

Common ones in small projects: one person knows everything, an outside service changes, the scope grows quietly, the parts are joined too late, exams or illness.

## 5. Check that it is worth it

For anything that costs real money or weeks of work:

- **What is it worth,** to whom, and how will you know?
- **Full cost:** building, plus hosting, services, support and upkeep for the time it will be used.
- **Build, buy or reuse:** compare them over the same period. Include learning, adapting, leaving later and the licence. Build the part that makes the product special, and buy the rest when you can.
- **Look up current prices** instead of trusting memory, and give the date.

You can explain the numbers, but financial decisions belong to the user.

## 6. Measure little, and for a reason

Start from a question and pick the measure that answers it. If no decision would change, do not collect it. Five at most.

| Question | Measure |
| --- | --- |
| Will we finish in time? | Work remaining after each week, against time left |
| How much should we take on next? | Average amount finished in the last three iterations |
| Where does work get stuck? | Time from start to finish, and how many items are open at once |
| Is quality slipping? | Serious defects found after release, and work done twice |
| Which code needs attention? | Files that are both complicated and often changed |

Look at trends, not single values. Never use these to rank people, or to compare teams by story points: the points mean something different in each team, and people will work for the number instead of the result.

## 7. Track it honestly

Count a piece only when it is finished, or half at most when it is started. "90% done" can stay true for weeks. When the plan and reality differ, say so at once, with the cause, the new range and the options: cut scope, move the date, change the order, or add help while there is still time for it to be useful.

## 8. Close it properly

At the end of an iteration or project, ask what was planned and what happened, what went better or worse than expected and why, and which one or two things to change next time. Record the real times next to the estimates. That is the history that makes the next estimate better. Include the **Skipped steps** from the profile, and ask which ones turned out to matter.

If the user skips a step here, note it in the profile, if there is one, and carry on.
