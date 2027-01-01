# Configuration management at Full level

Use this when a client, a regulator or a course asks for a configuration management plan. The topics are based on IEEE 828-2012, which is now inactive while a revision is in progress. The headings and wording here are our own. Do not describe a document as compliant with it; that needs a check against the full text.

Keep the plan to a page or two. Most of it should describe what the tools already do.

| Section | What to put in it |
| --- | --- |
| Purpose and scope | Which product, which stages, what is not covered |
| People | Who can propose, approve, merge and release. On a small team one person may hold several roles; say so |
| What is controlled | Each item, where it lives and how it is named: code, database changes, documents, test data, settings, build files, models. Leave out what can be regenerated |
| Baselines | Which agreed versions are fixed, when, and how they are marked. Often: requirements agreed, design agreed, release |
| How changes are decided | Part A of the skill, with who approves what size of change and how quickly |
| Status | How anyone can see what is proposed, agreed, in progress and released |
| Checks | When the audits below happen, and who does them |
| Outside items | Suppliers, libraries and services: versions, updates and what happens if one disappears |
| Tools, backup and access | Where everything is kept, who has access, and how it is restored |

## Release audits

**Does it do what was agreed?** For each requirement in this release, find the test result that shows it. Run the traceability check in `test-quality`. List every difference and who accepted it.

**Is it what we think it is?** Compare what will be delivered with the list: the right versions of every part, built from the tagged commit, with documents that match and nothing extra included. Build it again from the tag to prove it.

Record the date, who checked, what was found and what was done. An audit with no findings should still say what was looked at.
