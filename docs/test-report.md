# Test report, 25 December 2026

**Result: all planned tests passed. Five known defects are still open.**

| Suite | Where it ran | Tests | Passed | Failed | Known bugs confirmed |
|---|---|---|---|---|---|
| UI (Python) | Chrome | 21 | 18 | 0 | 3 |
| UI (Python) | Firefox | 21 | 18 | 0 | 3 |
| API (Python) | - | 16 | 12 | 0 | 4 |
| SQL data checks | - | 6 | 6 | 0 | 0 |
| UI (Java, TestNG) | Chrome | 7 | 7 | 0 | 0 |

"Known bugs confirmed" are tests for reported defects. They are expected to fail until the bug is fixed.
BUG-004 is checked with three different missing fields, so four API checks cover two bugs.

**Run:** [GitHub Actions run 13](https://github.com/priyanshu705/qa-automation-portfolio/actions/runs/51740027898) on
Ubuntu, all five jobs green. The Python tests were also run on Windows 11 with Chrome, with the same result.

## Open defects
| Bug | Severity | What happens |
|---|---|---|
| [BUG-001](bug-reports.md#bug-001-every-product-shows-the-same-image) | Medium | Every product shows the same image |
| [BUG-002](bug-reports.md#bug-002-sorting-name-z-to-a-does-not-change-the-order) | Medium | Sorting Z to A does nothing |
| [BUG-003](bug-reports.md#bug-003-typing-in-last-name-overwrites-first-name) | High | Last Name overwrites First Name, so checkout is blocked |
| [BUG-004](bug-reports.md#bug-004-creating-a-booking-without-a-required-field-returns-500) | Medium | A missing field gives 500 instead of 400 |
| [BUG-005](bug-reports.md#bug-005-deleting-a-booking-that-does-not-exist-returns-405) | Low | Deleting an unknown booking gives 405 instead of 404 |

BUG-001 to 003 happen only with the practice site's `problem_user` account, which has bugs on purpose.

## Not covered
Load, security, mobile browsers and Safari. See the [test plan](test-plan.md).
