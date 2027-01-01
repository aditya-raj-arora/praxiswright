---
name: start
description: Set up a new software project or a large new feature before any code is written. Picks the development approach, how much process is worth it (Light, Standard or Full), and checks licence, privacy and deadline rules, then records them in docs/engineering/profile.md. Use this whenever someone says they are starting, planning or kicking off an app, course project, hackathon entry, SaaS or team project, asks how to organise one, or asks which process or documents they need. Also use it when an existing project has grown and needs more structure. Do not use it for a bug fix, a small change or a question about code.
license: MIT
---

# Start a project

Decide how this project will be run, and write it down in one short file. The other praxiswright skills read that file, so a decision made once here saves asking again later.

The usual failure is not a missing document. It is either no process at all, or so much that people abandon it in week two. Aim for the least process that covers this project's real risks.

## 1. Look before asking

If there is a project folder, read the README, the dependency files, the git history and anything in `docs/engineering/`. If a `profile.md` already exists, update it instead of starting over.

Work out from that and from the conversation: what is being built, for whom, by how many people, by when, and what data it will hold. Ask only for what is missing and would change a decision below. Two or three questions in one message is plenty.

## 2. Pick the level

| Level | Fits | What will be asked for |
| --- | --- | --- |
| **Light** | Scripts, experiments, hackathons, one person, easily thrown away | One short file: the README or `requirements.md`, with a few requirements and a short test list. No profile |
| **Standard** | Coursework, portfolio apps, small teams | Three short files, `profile.md`, `requirements.md` and `design.md`, plus the README, tests and a finishing check |
| **Full** | Real users depending on it, a client, a formal review, or sensitive data | Standard, plus separate files for the plan, threats, tests, changes and operations, an agreed baseline and a closing report |

Default to Standard. Size is not the only signal: a small tool that handles health records, payments or children's data belongs at Full, because the cost of a mistake is high even though the code is short. When only one part is risky, keep the project at Standard and name that part as Full.

Say which level you picked and why in one sentence, and let the user change it.

## 3. Pick the approach

Match the way of working to what is most uncertain.

| Situation | Approach |
| --- | --- |
| Needs will become clearer as people use it | Short iterations, each ending in something that runs |
| It is not clear the idea is technically possible | A time-boxed experiment first. Write down the question it must answer, and plan to throw the code away |
| Scope and dates are fixed by a contract, hardware or a graded review | Plan the stages up front, with a review at the end of each, and still build in small steps inside them |
| Mostly keeping an existing system running | A flow of small changes with a limit on how many are open at once |

Course projects often need a mix: fixed review dates outside, short iterations inside. Put the review dates in the profile.

## 4. Check the things that are expensive to discover late

- **Rules from outside.** Tools that are required or banned, a report format, a coding standard, submission dates.
- **Personal data.** What is collected, why it is needed, where it is stored and when it is deleted. Collecting less is the cheapest protection. If a privacy law probably applies, such as GDPR in Europe or the DPDP Act in India, name it and suggest the user confirms what it requires. You are not giving legal advice.
- **Promises.** Anything promised here, such as deleting data after 90 days, also has to become a requirement. Otherwise nobody builds or tests it.
- **Licences.** The project's own licence if it will be public, and whether the licences of its main dependencies, datasets, fonts and models allow the planned use.
- **Who decides.** The person who can say yes to a change in scope. On a solo project, that is the user.
- **The biggest risks.** Up to three at Light and Standard: what could stop this working, and the first small step that would test it. The `plan-measure` skill keeps the fuller list, with estimates and dates.

## 5. Decide which documents earn their place

Create a document only if one of these is true: someone other than the author has to agree to it, a newcomer will need it, it will be kept up to date and used later, or an outside rule demands it. If none is true, leave it out and say so. A page nobody opens again costs time and slowly becomes wrong.

At Standard, keep to the three files and put the rest where people already look: the plan and risks in `profile.md`, security in `design.md`, scope changes in `requirements.md`, and how to run it in the README. Give a topic its own file only at Full, when a course or client asks for that document, or when its section has outgrown a page. If the documents are becoming longer than the code, cut them.

## 6. Write the profile

**At Light, skip this file.** Put one line about the level and the biggest risk in the README or `requirements.md`, and stop there. One page is enough for a weekend script.

Otherwise, create `docs/engineering/profile.md` from [assets/profile-template.md](assets/profile-template.md). Delete the parts that do not apply instead of filling them with "N/A". Keep it to about a page.

If there is no project folder, for example in a chat, give the user the file's contents to save.

## 7. Hand over

Finish with the level, the approach, the biggest risk and the next step. The next step is normally the `requirements` skill. If the biggest risk is technical, it is the experiment that tests it.

## When a step is skipped

These skills remind; they do not block. If the user wants to skip something, say in one sentence what the risk is, add a row to **Skipped steps** in the profile with the reason and date, and carry on. Do not raise it again until the finishing check. If the user has already said not to track this, respect that too.
