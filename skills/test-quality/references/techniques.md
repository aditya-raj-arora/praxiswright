# Test design techniques

One worked example each. Pick by the shape of the problem, not by habit.

- [Groups and edges](#groups-and-edges)
- [Decision table](#decision-table)
- [Causes and effects](#causes-and-effects)
- [State transitions](#state-transitions)
- [Pairwise combinations](#pairwise-combinations)
- [Branches and paths](#branches-and-paths)
- [Random steps against a simple model](#random-steps-against-a-simple-model)
- [Several at once](#several-at-once)
- [Mutation](#mutation)

## Groups and edges

Split the possible inputs into groups that should all be treated the same way, test one value from each, then test the edges, where most mistakes are.

*A discount code must be 6 to 10 characters long.*

| Group | Edge values to test |
| --- | --- |
| Too short | 0, 5 |
| Valid | 6, 10, and one in the middle such as 8 |
| Too long | 11 |

Three groups become six cases. Then do the same for another property, such as which characters are allowed. Change one thing at a time in the invalid cases, or one error can hide another.

## Decision table

Use this when several conditions decide the result together. With n yes/no conditions there are 2^n columns, so the table shows combinations nobody thought about.

*Free delivery: the order is over 500, or the customer is a member. Nothing is delivered free to remote areas.*

| | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Remote area | Yes | No | No | No | No |
| Over 500 | any | Yes | Yes | No | No |
| Member | any | Yes | No | Yes | No |
| **Free delivery** | No | Yes | Yes | Yes | No |

Column 1 stands for four combinations, because the other answers make no difference. Merge columns only when the rule really ignores them. Here that leaves five cases instead of eight.

## Causes and effects

This is a way to build a decision table from wordy rules. Number the causes (inputs) and effects (results), link them with AND, OR and NOT, and note causes that cannot occur together. Then work back from each effect to the combinations that produce it. It is worth the effort when a paragraph of rules has several results; for two or three conditions, go straight to the table.

## State transitions

Use this when the same action has different results depending on what happened before.

*An order can be paid, shipped or cancelled.*

| State | pay | ship | cancel |
| --- | --- | --- | --- |
| New | Paid | refuse | Cancelled |
| Paid | refuse | Shipped | Cancelled, refund |
| Shipped | refuse | refuse | refuse |
| Cancelled | refuse | refuse | refuse |

Every cell is a case: four allowed moves and eight refusals. The refusals are the ones usually missed, and they are where double payments come from.

## Pairwise combinations

Use this when there are many independent settings and testing every combination is unrealistic. Many configuration faults involve only one or two settings, so cover every pair of values at least once.

*Browser (Chrome, Firefox), role (admin, user), language (English, Hindi): 8 combinations.*

| Case | Browser | Role | Language |
| --- | --- | --- | --- |
| 1 | Chrome | admin | English |
| 2 | Chrome | user | Hindi |
| 3 | Firefox | admin | Hindi |
| 4 | Firefox | user | English |

Four cases cover all 12 pairs. The saving grows quickly: four settings with three values each fall from 81 combinations to 9. These tables are also called orthogonal arrays. For larger sets, generate the table with a tool instead of by hand. Add any specific combination you know to be risky, because pairwise can miss faults that need three settings together.

## Branches and paths

Use this inside one complicated function. Aim for each decision to be both true and false at least once. The number of independent paths is the number of simple yes/no decisions plus one, which is also a hint: above about ten, split the function.

For a loop, try zero passes, one, two, a typical number and the maximum.

Coverage shows which code was run, not whether the result was checked. Use it to find untested code, never as proof of quality.

## Random steps against a simple model

Your own examples cover what you thought of. Let a tool choose instead. Write a tiny version of the rules, such as a plain list of bookings. Then have the tool run hundreds of random steps on both the software and the list, and compare them after every step. When they differ, it shrinks the run to the shortest one that still fails.

Python has Hypothesis (its stateful tests) and JavaScript has fast-check. It suits software with stages, dates and rules that affect each other. Take the simple version from the requirements, never from the code.

Keep the hand-written edge cases as well. Random steps are weak at rare exact values, such as one precise second or a very large number. Plant a fault or two to see that the random test can fail.

## Several at once

Test every limit and every "only one" rule with many requests at the same moment, not only one after another. Hold them at a common start, release them together, and count how many got through. A limit can pass every one-by-one test and do nothing against a crowd.

## Mutation

This tests the tests. Make one small wrong change, such as `<` to `<=`, and run them. If nothing fails, a case is missing. A tool makes hundreds of such changes and lists the ones no test noticed, called survivors.

| Language | Tool |
| --- | --- |
| Python | mutmut |
| JavaScript, TypeScript | Stryker |
| Java | PIT |

Check the tool's current documentation for how to set it up.

1. **Start from passing tests, on a copy.** Limit the run to the files that changed; the whole project can take a long time.
2. **Plant one or two survivors by hand** before you believe the list. A tool that is set up wrongly also reports survivors.
3. **Sort the survivors.** Harmless ones change nothing a person could notice, such as the letter case of an SQL keyword. The rest are missing tests. Look for groups: a whole function with no test matters more than ten separate lines.
4. **Write a test for each gap that matters,** taking the expected result from the requirement. Then run the tool again, because a new test that passes has not yet shown that it catches anything. If a new test fails at once, you have found a defect.
5. **Cover by hand what the tool skips.** mutmut leaves out code outside functions and may skip decorated functions, which in many web frameworks means the page handlers. Templates, SQL constraints and settings are usually skipped too. Plant faults there yourself: a missing security header, a wrong limit, a wrong user.

Do not aim for 100%. The score depends on how many harmless changes the tool makes, so give the number together with what is left and why.

Also check that tests do not pass by luck of place. Run them with the computer set to another time zone if the software deals with dates.
