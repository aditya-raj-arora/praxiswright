---
name: design
description: Decide how a system or large feature will be structured before coding it, and record why, in docs/engineering/design.md. Covers architecture, splitting work into modules or classes, responsibilities, UML-style diagrams, design patterns, decision records and an SDD. Use this when someone asks how to structure or architect an app, which architecture or pattern to use, how to split a system into parts, or wants class, sequence, component or deployment diagrams or a design document. Do not use it for visual or screen design, for database tables alone, or for a small change that fits the existing structure.
license: MIT
---

# Design

Choose a structure that meets the needs that are hardest to meet, and write down why. Code shows what was built. It cannot show which options were rejected, so the next person repeats the argument or undoes the decision by accident.

## Set the depth

Read `profile.md` and `requirements.md` in `docs/engineering/` if they exist. Without a profile, judge the level yourself and say so.

- **Light:** a sentence or two and perhaps one sketch. Often no file is needed.
- **Standard:** `design.md` from [assets/design-template.md](assets/design-template.md).
- **Full:** the same, plus the views in [references/sdd-outline.md](references/sdd-outline.md) and a review before coding.

If `docs/engineering/templates/` holds a design template, follow its headings and keep its contents private.

In an existing codebase, read how it is already built and fit in with it. A second way of doing the same thing is a cost, even if it is a better way.

## 1. Find what drives the structure

Most requirements fit any sensible structure. A few decide it. Pick the three to five that would be hard to add later: usually qualities such as response time, number of users, working offline, privacy or how often something changes, plus fixed constraints such as the platform, the team's skills and the deadline.

Write each driver as a situation with a measure: "When 200 students book at 9:00, each gets an answer within 2 seconds." Refer to its requirement ID.

## 2. Compare real options

Sketch two or three structures that could work, including the simplest one. For each, say how it handles the drivers, what it costs and what it makes harder. [references/choices.md](references/choices.md) lists common structures and patterns with the reasons not to use them.

Prefer the simplest option that meets the drivers. One deployable application with clear internal modules suits most small teams. Separate services pay off when parts must scale, deploy or fail separately, and they cost a great deal in running and debugging.

Recommend one and give the reason. The user makes the choice.

## 3. Give each part one job

1. List the things and actions in the requirements. Nouns suggest candidates for classes or modules and verbs suggest responsibilities, but many are only attributes, duplicates or outside the system, so prune the list.
2. For each part, write what it knows, what it does and which parts it needs. If the job needs the word "and", consider splitting it. If two parts always change together, consider joining them.
3. Keep dependencies pointing one way, from details such as screens, databases and outside services towards the core rules. The core can then be tested without them.
4. Write down the agreement at each boundary: inputs, outputs, errors, and who owns the data.

Use a pattern only when you can name the problem it solves here. "It might be useful later" is not a problem yet.

## 4. Draw only what helps

| To show | Draw |
| --- | --- |
| What the system connects to | Context diagram |
| The main parts and what depends on what | Component diagram |
| Who calls whom, in what order | Sequence diagram, for the one or two trickiest flows |
| Things and how they relate | Class diagram, without listing every getter |
| Something with stages | State diagram |
| What runs where | Deployment diagram |

Use Mermaid in Markdown unless the project uses something else, so the diagram lives next to the text and shows up in version control.

## 5. Try to break it on paper

Walk each driver, and each main failure, through the design step by step. What happens when the database is slow, when the same request arrives twice, or when an outside service is down? Name the weak points and the trade-offs. If something can only be settled by trying it, propose a small experiment before building on it.

Where a rule must hold while several things happen at once, such as a limit, a booking or a payment, follow [references/order-of-steps.md](references/order-of-steps.md). Look above all for a step that reads something and a later step that acts on it.

At Full, have someone other than the author do this, or use the review steps in the `test-quality` skill.

## 6. Record the decisions

For each decision that would be expensive to reverse, record the situation, the options, the choice, the reason and what would make you change your mind. A few lines each is enough. If the project already keeps decision records, add to those. When a decision changes, mark the old one as replaced instead of deleting it.

Refer to requirement IDs throughout, so the traceability check can follow them.

## Hand over

Say which structure was chosen, the main trade-off and the riskiest part. Then point to whichever of these the project needs: `data` for stored data, `interface` for screens, `security-network` for accounts, private data or network calls, and `build` to start coding.

If the user skips a step, note it under **Skipped steps** in the profile, if there is one, and carry on.
