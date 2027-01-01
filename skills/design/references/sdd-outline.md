# Extra views at Full level

Use these when the design will be reviewed or handed to another team. The topics are based on ISO/IEC/IEEE 42010:2022 for architecture and IEEE 1016-2009 for software design descriptions. IEEE 1016 is now inactive but is still widely taught. The headings and wording here are our own. Do not describe a document as compliant with either standard; that needs a check against the full text.

Each view answers a question that a particular reader has. Leave out views nobody needs.

| View | Question it answers | Mainly for |
| --- | --- | --- |
| Readers and concerns | Who relies on this design, and what does each need to know? | Everyone |
| Context | What is outside the system, and what passes across the boundary? | Client, testers |
| Composition | What are the parts, and what is each responsible for? | Developers |
| Dependencies | What breaks if this part changes? | Maintainers |
| Interfaces | How exactly is each part used, and what errors can come back? | Other teams |
| Behaviour | What happens over time in the important flows? | Developers, testers |
| Data | What is stored, and which rules must always hold? | Developers, administrators |
| Deployment | What runs where, and what happens when a machine is lost? | Operations |
| Decisions | What was chosen, what was rejected, and why? | Future maintainers |

Then check that the views agree with each other: every part in one view exists in the others under the same name, and every agreed requirement is covered by at least one part.
