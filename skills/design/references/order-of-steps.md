# Check every order of steps

Use this where two things can happen at once and a mistake would hurt: limits, bookings, stock, payments, retries, or work that several people or programs change. Ordinary tests try one order of steps. This looks for the order nobody imagined, before the code exists.

Skip it for a single-user script, or where one database rule already makes the mistake impossible.

## The pattern to look for

**Look, then act.** One step reads something (a count, a balance, whether a place is free), and a later step acts on it. Anything can happen in between. A slow step in the middle, such as checking a password or calling a payment service, makes the gap wide.

Usual repairs: do both in one transaction that takes the lock first; let a database constraint refuse the second; or record the attempt before the slow part and remove it if it did not count.

## By hand

1. Write the rule from the requirement: "no more than 5 wrong passwords are checked in 15 minutes".
2. List the steps of the flow, with every read and every write as its own line.
3. At each gap, ask: what if another copy of this flow runs here? What if it stops here and never continues? What if this step runs twice?

## With a tool

A model checker tries every order for you. TLA+ is free and needs Java. Ask before downloading it, and get `tla2tools.jar` from the TLA+ project's own releases. NuSMV and SPIN do similar work; use one the user knows.

1. Copy [LimitExample.tla](../assets/LimitExample.tla) and its `.cfg`, and replace the steps with yours. Model the design, not the code, and leave out everything the rule does not depend on.
2. Keep the numbers tiny: two or three users, a limit of one or two. Most ordering mistakes show with very few, and larger numbers can take hours.
3. Run it: `java -cp tla2tools.jar tlc2.TLC -config LimitExample.cfg LimitExample.tla`
4. **See it fail once.** Remove a protection from the model and check that the tool objects. A model that cannot fail proves nothing. The example fails as supplied, and passes with `RecordFirst = TRUE`.
5. Read a failure as a story: who did what, in which order. Then decide whether the design or the model is wrong.

## Then check the real thing

A model shows a mistake in the design as you described it. Before reporting a defect, make it happen in the running software: send the requests at the same moment and count the results. Keep that as a test. After a fix, run both again.

A model that passes covers only the steps and sizes in it. Say what they were.
