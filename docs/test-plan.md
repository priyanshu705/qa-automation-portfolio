# Test plan

## What is tested and why
Two public practice applications: the Sauce Demo shop (UI) and the Restful-Booker hotel booking service (API), plus a
small shop database made for this project (SQL). The aim is to protect the paths a business loses money on when they
break: logging in, choosing a product, paying, and creating or changing a booking.

## In scope
| Area | Type of test | How |
|---|---|---|
| Login, products, cart, checkout | Functional, end to end, negative | Selenium + PyTest, Chrome and Firefox |
| Login, products (second language) | Functional, data-driven | Selenium + TestNG in Java |
| Bookings: create, read, update, delete, filter | Functional, negative, schema | PyTest + requests, Postman |
| Orders and customers | Data checks | SQL queries run by PyTest |

## Out of scope
Load and security testing (these are other people's public servers), mobile browsers, and visual design.

## Order of risk
1. **High:** login, checkout, booking create/update/delete, access without login or token.
2. **Medium:** sorting, form validation, booking filter, data checks.
3. **Low:** product images.

High-risk checks carry the `smoke` marker where they are quick, so `pytest -m smoke` answers "is it worth testing further?"

## Entry and exit
- **Start** when the practice site opens (the API tests first wait up to 60 seconds, because the free server sleeps).
- **Done** when every planned case has run, no unexplained failure is left, and every defect has a report.

## Known defects
A confirmed bug gets a report in [bug-reports.md](bug-reports.md) and a test marked `xfail(strict=True)`. The suite
stays green while the bug exists and turns red when it is fixed, so the report gets closed.

## Risks
| Risk | What is done about it |
|---|---|
| The practice sites change or go down | Weekly run; UI and API jobs are separate |
| Timing problems (flaky tests) | Explicit waits only, no fixed sleeps, no automatic retries that would hide them |
| Tests disturb each other | New browser per test; each API test makes and deletes its own booking |
