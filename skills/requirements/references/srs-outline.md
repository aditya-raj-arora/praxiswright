# Extra sections at Full level

Use these when someone outside the team has to approve the requirements, or a contract or review depends on them. The topics are based on ISO/IEC/IEEE 29148:2018, the current standard for requirements, which took over from the older IEEE 830. The headings and wording here are our own. Do not describe a document as compliant with the standard; that needs a check against its full text.

Add only the sections that have something to say.

| Section | What to put in it |
| --- | --- |
| Document control | Version, date, author, who reviewed it, who approved it |
| Purpose and readers | What the document is for and who relies on it |
| Terms | Words with a special meaning in this project |
| Context | How the system fits with the people, software and hardware around it. A simple diagram helps |
| Kinds of user | Each group, what they do and how often, and what they are allowed to do |
| Outside connections | Screens, hardware, other software and networks: what passes across each, in which direction and in what format |
| Data | What is stored, for how long, how much, and who owns it |
| Ways of working | Normal use, setup, maintenance, and what still works when part of the system fails |
| Laws and standards | Each rule that applies, and the requirements that satisfy it |
| How each will be verified | Test, demonstration, inspection or analysis, next to each requirement ID |
| Later releases | Deferred requirements and when they will be looked at again |

## Recording the agreement

At Full level, the agreed list becomes a baseline: a named version that later changes are measured against.

1. Give it a version, such as 1.0, and record who agreed and when.
2. Mark that version so it can be found again, for example with a git tag such as `requirements-1.0`. Ask before creating the tag.
3. From then on, each change goes in the **Changes** table with its reason, its effect and who approved it.
