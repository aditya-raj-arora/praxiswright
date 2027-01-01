# Calculations, with examples

Work these out with code or a spreadsheet, not in your head, and show the inputs. A precise-looking result from guessed inputs is still a guess, so round it.

## Three-point estimate

Expected = (best + 4 x likely + worst) / 6. Spread = (worst - best) / 6.

*Best 2 days, likely 4, worst 12:* expected = (2 + 16 + 12) / 6 = **5 days**. Spread = 10 / 6 = about 1.7 days.

For several pieces in a row, add the expected values. For the spread, square each one, add them, and take the square root. This assumes that the pieces go wrong independently. In practice one cause often delays several, so treat the result as optimistic.

## Critical path

*A takes 3 days. B takes 5 and waits for A. C takes 2 and waits for A. D takes 4 and waits for B and C.*

The paths are A-B-D = 12 days and A-C-D = 9 days. The earliest finish is **12 days**. A, B and D have no slack. C can slip 3 days without changing the finish.

## Risk exposure

Exposure = likelihood x cost if it happens.

*A 30% chance of losing 10 days = 3 days. A 5% chance of losing 40 days = 2 days.* Deal with the first one first, but do not ignore the second if the project could not survive it.

## Remaining iterations

*Finished in the last three iterations: 18, 24 and 21 points. Remaining: 105.* The average is 21, so about **5 more**. At the slowest rate it is 105 / 18 = 5.8, so say "5 to 6, if nothing is added".

## Earned value

This compares work done with both the schedule and the effort. All three figures use the same unit.

*Planned by now: 40 hours of work. Finished: work that was planned to take 30 hours. Actually spent: 35 hours. The whole project was planned at 100 hours.*

| Figure | How | Result | Meaning |
| --- | --- | --- | --- |
| Schedule index | 30 / 40 | 0.75 | Behind: three quarters of the planned work is done |
| Cost index | 30 / 35 | 0.86 | Each hour spent produces less than planned |
| New total | 100 / 0.857 | about 117 hours | If the rest goes like this so far |

Below 1 is worse than planned, and above 1 is better. It is worth the trouble only when the plan was detailed enough to measure against.

## Build or buy

*Buying costs 2,000 a month. Building costs 60,000, then 500 a month to run.* The saving is 1,500 a month, so building pays for itself after 60,000 / 1,500 = **40 months**, before counting delay and risk. If the product may not live that long, buy.
