---------------------------- MODULE LimitExample ----------------------------
\* A small example to copy and change. The rule: at most Limit tries are let through.
\* Run it with RecordFirst = FALSE and the rule breaks: several tries are counted
\* before any of them is recorded. With TRUE, counting and recording are one step.
EXTENDS Naturals
CONSTANTS Tries, Limit, RecordFirst
VARIABLES step, recorded, used
vars == <<step, recorded, used>>

Init == /\ step = [t \in Tries |-> "new"]
        /\ recorded = 0
        /\ used = 0

\* Each action below is one step that nothing can interrupt. Between steps, anything can happen.
Count(t) == /\ step[t] = "new"
            /\ step' = [step EXCEPT ![t] = IF recorded < Limit THEN "allowed" ELSE "refused"]
            /\ recorded' = (IF RecordFirst /\ recorded < Limit THEN recorded + 1 ELSE recorded)
            /\ UNCHANGED used

Use(t) == /\ step[t] = "allowed"
          /\ step' = [step EXCEPT ![t] = "used"]
          /\ used' = used + 1
          /\ UNCHANGED recorded

Record(t) == /\ step[t] = "used"
             /\ step' = [step EXCEPT ![t] = "done"]
             /\ recorded' = (IF RecordFirst THEN recorded ELSE recorded + 1)
             /\ UNCHANGED used

Next == \E t \in Tries : Count(t) \/ Use(t) \/ Record(t)
Spec == Init /\ [][Next]_vars

LimitHolds == used <= Limit
=============================================================================
