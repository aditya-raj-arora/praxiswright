# Checking requirements

Read the list as someone who has to build it, then as someone who has to test it.

## Each requirement

| Check | Warning sign | Fix |
| --- | --- | --- |
| It can be tested | "fast", "easy", "secure", "user-friendly", "etc." | Replace the word with a number or something visible |
| It has one meaning | Two people would picture different screens | Add an example, or define the term once |
| It is one requirement | "and", "also", "as well as" between two results | Split it |
| It is needed | Nobody can name who would miss it | Defer it |
| It says what, not how | It names a library, table or button position | Move that to the design, or record it as a constraint |
| It covers failure | Only the successful path is described | Add wrong input, no connection, no permission, empty list |
| It is possible | It depends on data or access the project does not have | Mark it as a risk and test it early |
| Its source is honest | Your own idea is written as the user's request | Set the source to `Suggested` |

## The whole list

- **Contradictions.** For example, "no account needed" and "see your past orders".
- **Actions without a partner.** If something can be created, can it be seen, changed and deleted? If someone can join, can they leave?
- **People with no requirements.** Everyone listed as a user should have at least one. Check administrators and support staff.
- **First use and empty states.** What does a new user with no data see?
- **Limits.** The largest file, the longest name, the most users, two people changing the same thing at once.
- **Time.** Time zones, expiry, clocks, and what happens at a deadline.
- **Same word, two meanings.** Pick one word for each thing and use it everywhere.

Report problems by ID, with a suggested rewrite for each. Do not quietly change the meaning of something the user has already agreed.
