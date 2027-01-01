# praxiswright

*Praxis* is theory put into practice. A *wright* is someone who makes things.

Software engineering courses teach requirements, scope control, test design and reviews. Then a real project starts and most of it is skipped, because nothing in the workflow asks for it. praxiswright is a set of Claude skills that bring each step up when it is due, and size it to the project.

## Skills

| Skill | Loads when you | Leaves behind |
| --- | --- | --- |
| `start` | Begin a project or large feature | `profile.md`: approach, level, data and licence checks |
| `requirements` | Describe what to build | `requirements.md`: numbered, testable requirements and an agreed scope |
| `plan-measure` | Ask how long, how much or what first | A plan with ranges, risks, costs and a few useful measures |
| `design` | Choose a structure or pattern | `design.md`: parts, diagrams and the reasons for decisions |
| `data` | Design how data is stored or processed | The data section of `design.md` |
| `interface` | Plan screens and flows | The interface section of `design.md`, and usability findings |
| `security-network` | Add accounts, private data, an API or outside services | Threats, defences and failure handling |
| `build` | Start coding a planned project | Conventions, dependency choices and a build order |
| `test-quality` | Ask what to test, or say something is finished | Tests that name their requirement, and an evidence-based verdict |
| `change-release` | Change something agreed, or ship a version | Recorded changes, a change log and a way back |
| `operate-maintain` | Run live software, or change old code | Running instructions, monitoring, backups and incident reviews |

You can start at any point. Each skill works on its own and uses whatever files already exist.

The files are plain Markdown and go in `docs/engineering/` in your project.

You do not have to call the skills by name. If you want to, use for example `/praxiswright:requirements`.

## Install

In a terminal, with Claude Code:

```
claude plugin marketplace add aditya-raj-arora/praxiswright
claude plugin install praxiswright@praxiswright
```

## As much process as the project needs

| Level | For | You get |
| --- | --- | --- |
| Light | Scripts and experiments | One short file, no profile |
| Standard | Coursework, portfolio apps, small teams | Three short files, your README, tests and a finishing check |
| Full | Clients, formal reviews, sensitive data | Standard, plus separate plan, threat, test, change and operations files, and a baseline |

The skills remind you; they never block you. The one exception is that Claude asks for a clear yes before anything is published, deployed or permanently deleted. A skipped step is noted with your reason and comes up once more at the finishing check.

## Using your own document formats

Put your college's or client's templates in `docs/engineering/templates/` in your project, and the skills will follow their headings. Add that folder to `.gitignore` if the templates are not yours to publish.

## The traceability check

`skills/test-quality/scripts/trace_check.py` lists requirements that no design, code or test mentions. Claude runs it during the finishing check, and you can run it yourself:

```
python skills/test-quality/scripts/trace_check.py --root path/to/project
```

It needs Python 3.9 or later and nothing else. It reads the text files in the project folder you give it. It does not write files, use the network or install anything.

A link shows that a file names a requirement. It does not show that the work is correct.

## What this plugin runs, sends and stores

It has 11 skills and the script above. It has no hooks, MCP servers or telemetry, and sends nothing anywhere itself. The skills ask Claude to create or edit Markdown files in your project's `docs/engineering/` folder, and to run your project's own tests. `build` and `change-release` also guide Claude while it writes code or prepares a release in your project.

## Where the ideas come from

The plan follows the knowledge areas in the SWEBOK Guide, version 4. At the Full level, document topics are based on these standards:

- Requirements: ISO/IEC/IEEE 29148:2018
- Architecture and design: ISO/IEC/IEEE 42010:2022 and IEEE 1016-2009
- Test documents: ISO/IEC/IEEE 29119-3:2021
- Configuration management: IEEE 828-2012

IEEE 1016 and IEEE 828 are inactive but still widely used. The interface check uses numbers from WCAG 2.2. All wording here is original, and using these skills does not make a project compliant with any standard.

This is an independent project. It is not affiliated with or endorsed by IEEE, ISO, Anthropic or any university.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Licensed under [MIT](LICENSE).
