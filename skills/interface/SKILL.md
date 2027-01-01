---
name: interface
description: Plan the screens and flows of an app or website around what its users are trying to do, then check usability and accessibility. Covers personas, user flows, wireframes, empty, loading and error states, interface wording, keyboard and screen-reader access, and small usability tests. Use this when someone is planning screens, navigation, a form, onboarding or a dashboard, asks whether an interface is easy to use or accessible, or wants a usability test plan. Do not use it for colours, branding or visual polish alone, or for a small styling fix.
license: MIT
---

# Interface

Plan the interface from the user's task, not from the database or the feature list. Most problems people have are with flow, wording and missing states, and those are much cheaper to fix in a sketch than in code.

If a visual design skill is installed, let it handle style, and use this one for flow, states, access and testing.

## Set the depth

Read `profile.md` and `requirements.md` in `docs/engineering/` if they exist, and look at the screens and components that already exist. Without a profile, judge the level yourself and say so.

- **Light:** the main flow in a few lines.
- **Standard:** an **Interface** section in `design.md` covering the steps below.
- **Full:** the same, plus a usability test with a written result and a full accessibility check.

## 1. Know who and where

Describe one or two typical users in three or four lines each: what they want to get done, what they already know, and the conditions they work in, such as a phone, one hand, poor signal, sunlight or a second language. Base this on real people or facts. If it is a guess, call it a guess and suggest who to ask.

## 2. Lay out the main tasks

For each High requirement with a screen, write the steps from where the user starts to where they are finished. Then look for steps to remove: information you already have, a choice with an obvious default, a confirmation nobody reads.

Give each screen one main purpose and one main action.

## 3. Sketch before building

Make a rough wireframe of the key screens, in text, HTML or whatever tool the user prefers. Leave out colour and polish, so that the discussion stays on the flow. Offer two different arrangements when the best one is not obvious.

## 4. Cover every state

For each screen, decide what the user sees when:

- there is nothing yet, such as on first use. Say what goes here and how to add it;
- it is loading, and when loading is slow;
- something went wrong. Say what happened, whether their work is safe and what to do next, without blaming them;
- there is too much: long names, hundreds of rows, large text;
- they are not allowed, or are signed out halfway through;
- it worked.

Before a destructive action, offer undo if you can. Ask for confirmation only when it cannot be undone, and name what will be lost.

## 5. Build access in

Work through [references/interface-check.md](references/interface-check.md). Using real HTML elements or the platform's own controls gives you most of this for nothing. Accessibility added at the end usually means rebuilding.

## 6. Watch someone use it

Five people is enough to find many of the serious problems, and even one is far better than none. They should not be the people who built it.

1. Give a goal, not instructions: "You want to return this book early", not "Click Returns".
2. Stay quiet and watch. Note where they hesitate, go back or guess wrong.
3. Record whether they finished, how long it took, and what confused them.
4. Fix the problems that stopped people first, then test again.

Get permission before recording anyone, and do not keep more about them than you need. If nobody is available, walk through the tasks yourself using the check list, and say clearly that this is not a user test.

Write the flows, the states and the test findings in `design.md` with their requirement IDs. If the user skips a step, note it under **Skipped steps** in the profile, if there is one.
