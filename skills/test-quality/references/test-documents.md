# Test documents

The topics are based on ISO/IEC/IEEE 29119-3:2021, the current standard for test documentation. Many courses still teach the names from the older IEEE 829: test plan, test log, test incident report and test summary report. The headings and wording here are our own. Do not describe a document as compliant with the standard; that needs a check against its full text.

At Standard, write one of these only when someone will read it, such as a teacher or client who asks for it. At Full, use all four. Leave out anything with nothing to say.

## test-plan.md

```markdown
# Test plan: project and version

## What is tested, and what is not
Features covered, features left out, and why.

## Risks
| What could go wrong | Likelihood | Damage | How testing responds |

## Approach
Levels (unit, integration, system, acceptance), techniques, tools, and what is automated.

## Environment and data
Versions, devices, accounts and test data. No real personal data.

## Exit criteria
What must be true to stop testing. When to pause, and when to restart.

## Cases
| ID | Requirement | Start | Action or input | Expected result | Level | Priority |

## Who and when
People, dates, and who approves the result.
```

## Test log

One row per run, in the order it happened. If a tool already produces this, link to its output.

```markdown
**Build:** version or commit   **Environment:**   **Run by:**

| Date and time | Case | Result | Notes or defect ID |
```

Results are Pass, Fail, Blocked or Not run. Do not leave out runs that were repeated: a test that fails and then passes is information.

## Defect report

```markdown
### DEF-001: What is wrong, in one line

- Requirement:
- Found in: version, environment, date, case
- Severity: Critical, High, Medium or Low
- Priority: High, Medium or Low
- Status: Open, Fixed, Retested, Closed or Will not fix
- Happens: every time, sometimes or once

Steps:
1.

Expected:
Actual:
Cause: once it is known, and what allowed it
Added test:
```

Severity guide: **Critical** loses data, exposes private information or stops the main purpose. **High** breaks an important feature with no reasonable way around it. **Medium** has a way around it. **Low** is cosmetic.

## test-report.md

```markdown
# Test report: project and version

**Verdict:** ready, ready with known gaps, or not ready, and the main reason

## What was tested
Version, environment and dates. Differences from the plan.

## Results
| Requirement | Cases | Passed | Failed | Not run |

## Open defects
| ID | Severity | What it means for users |

## Not tested
What was left out, and the risk that leaves.

## Recommendation and lessons
What to do next, and what to change next time.
```

Copy the numbers from the real results. If the totals do not add up, find out why before sending it.
