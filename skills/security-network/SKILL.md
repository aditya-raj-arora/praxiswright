---
name: security-network
description: Find what could go wrong with an application's security and network use while it is being designed, and record the threats and defences. Covers sign-in and permissions, private data, secrets, input handling, API contracts, timeouts, retries, rate limits and behaviour when a service is down. Use this when someone is adding accounts, roles, payments, file upload, personal data, an API, webhooks, real-time updates or an outside service, or asks whether an app they own is secure or will cope with a bad connection. Do not use it for attacking systems, for home or office network setup, or to review one small code change.
license: MIT
---

# Security and network

Two assumptions cause most of these failures: that everyone uses the application as intended, and that the network always answers. Check both while the design is still easy to change.

Work only on systems the user owns or has permission to test. This is a design review, not a penetration test or a guarantee, so do not call anything "secure". Say what was checked.

## Set the depth

Read `profile.md`, `requirements.md` and `design.md` in `docs/engineering/` if they exist. Without a profile, judge the level yourself. Health, payment, identity, location or children's data means Full for the parts that touch it, however small the project is.

- **Light:** the short list at the end of this file.
- **Standard:** a **Security** section in `design.md` with the five or so threats that matter, using the threat table in [assets/threats-template.md](assets/threats-template.md).
- **Full:** the whole template as `threats.md`, plus a review by someone else and tests for every High threat. Suggest a professional review before real users depend on it.

## 1. List what is worth protecting

Data, money, accounts, reputation and the service staying up. For each, say who would want it or could damage it by accident. Include insiders and honest mistakes.

## 2. Mark where trust changes

Follow the data from its source to where it is stored. Mark each place where it passes from something you do not control to something you do: browser to server, server to outside service, upload to storage, user to administrator. The defences belong at those lines. Anything running on the user's device can be changed by the user, so a check there is a convenience and the server has to check again.

## 3. Ask what could go wrong at each line

Use the questions in [references/threat-questions.md](references/threat-questions.md). For each real threat, note what would happen, how likely it is and how bad, each as High, Medium or Low.

## 4. Decide what to do

For each threat: remove the cause, reduce it, hand it to someone better placed, or accept it knowingly. Removing is best: data you do not collect cannot leak.

Defaults worth having in nearly every application:

- **Sign-in:** use an established library or provider. If you must store passwords, use a slow salted hash made for passwords, such as Argon2id. Offer a second factor or passkeys where accounts matter. Limit repeated attempts. Record each attempt before the slow password check, or many guesses sent together all pass the limit; test it with requests sent at the same moment.
- **Permission:** refuse by default and check on the server for every request. Check that this user may touch this record, not only that they are signed in. Missing that second check is one of the commonest serious mistakes.
- **Input:** check type, length and range at the boundary. Send values to the database separately from the query text. Escape on output for the place where the text is going.
- **Secrets:** keep them out of the code, the repository, logs and anything sent to the browser. If one has been committed, replace it; deleting the line is not enough because the history keeps it.
- **Data:** encrypt it in transit and keep only what is needed. Keep personal data and passwords out of logs.
- **Dependencies:** keep few, pin the versions, and watch for security updates.
- **Privileges:** give each part, key and account the least access that lets it work.

## 5. Plan for the network failing

For every call that leaves the process, decide:

| Question | Sensible default |
| --- | --- |
| How long to wait? | Always set a timeout. Many libraries wait far too long, or for ever |
| Try again? | Only when repeating is safe. A few times, with growing and slightly random waits |
| What if the first try worked but the answer was lost? | Send a unique key with the request so that the server can recognise a repeat |
| What does the user see? | A clear message, with their work kept and a way to try again |
| What if it stays down? | Stop calling for a while, and carry on without that feature if possible |
| What if we are the ones flooding it? | Limits, queues, and pages instead of endless lists |

For an API of your own, write down the paths, inputs, outputs, error format, limits and how it will change without breaking old clients. For live updates, decide what happens after a reconnection: how missed messages are fetched, and how duplicates and wrong order are handled.

## 6. Turn it into work

Each defence becomes a requirement or an acceptance check, with an ID, and gets a test. Protections that are only a setting, such as cookie flags, headers and expiry times, need a test too, because nothing looks wrong when one is lost. Include tests that should be refused: another user's record, an expired session, a file that is too large, a repeated request.

Finish with the highest remaining risk and what has been accepted, by whom. If the user skips a step, name the risk in a sentence, note it under **Skipped steps** in the profile, if there is one, and carry on.

## Light list

- No secrets in the code or its history
- Every address that changes or shows private data checks who is asking
- Input is checked on the server
- Outside calls have a timeout
- Dependencies come from the real source and have no known serious problems
