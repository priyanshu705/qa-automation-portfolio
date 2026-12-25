# QA Automation Portfolio

[![tests](https://github.com/priyanshu705/qa-automation-portfolio/actions/workflows/tests.yml/badge.svg)](https://github.com/priyanshu705/qa-automation-portfolio/actions/workflows/tests.yml)

UI, API and database test automation for public practice applications, written as a personal learning project:

- **UI:** [Sauce Demo](https://www.saucedemo.com) (an online shop made for automation practice) with **Python,
  Selenium WebDriver and PyTest**, using the **Page Object Model** and **data-driven** tests.
- **API:** [Restful-Booker](https://restful-booker.herokuapp.com/apidoc/index.html) with **PyTest + requests**
  and a **Postman** collection (run with **Newman**).
- **Database:** **SQL** data checks on a small shop database with planted mistakes.
- **Java:** the login, sorting and cart tests again with **Selenium, TestNG and Maven**, in [java-testng](java-testng).
- **CI:** **GitHub Actions** runs everything on each push, the UI tests in **Chrome and Firefox**, and stores the reports.

| | Count |
|---|---|
| Automated UI tests (Python) | 18 (+3 known-bug checks), in 2 browsers |
| Automated API tests | 12 (+4 known-bug checks) |
| SQL data checks | 6 |
| Automated UI tests (Java) | 7 |
| Postman requests / assertions | 8 / 13 |
| Bugs found and reported | 5 (3 UI, 2 API) |

**Documents:** [test plan](docs/test-plan.md) · [test cases](docs/test-cases.md) ·
[bug reports](docs/bug-reports.md) · [test report](docs/test-report.md)

One of the reported bugs (BUG-001): every product shows the same picture.

<img src="docs/images/bug-001-same-image.png" width="560" alt="Products page where all products show the same dog picture">

## What is tested
- **Login:** valid user, locked-out user, wrong password, empty fields (5 cases from `data/login_cases.json`),
  and that the products page cannot be opened without logging in or after logging out.
- **Products:** sorting by name and price (4 orders), add/remove items and the cart badge, product images.
- **Checkout:** a full purchase end to end (item total, tax and final total checked), removing an item in the
  cart, and required-field validation (3 cases).
- **API:** health check, create / read / full update / partial update / delete, filter by name, response time,
  JSON schema (field names and types), and negative cases: update without a token (403), wrong password, unknown id (404), unsupported
  `Accept` header (418).
- **Database:** duplicate customers, orders without a customer or items, totals that do not match the items, and
  orders shipped before they were placed.
- **Bugs:** three on the `problem_user` account (its defects are there on purpose) and two in the API, where wrong
  status codes come back. Each has a bug report. Those tests are `xfail(strict=True)`: green while the bug exists, red the day it is fixed.

## Project structure
```
pages/            Page Objects: one class per page, all locators live here
  base_page.py    explicit waits and shared actions (no time.sleep in the UI tests)
tests/ui/         Selenium tests (login, products, checkout, known bugs)
tests/api/        API tests + fixtures (session, auth token, booking created and cleaned up per test)
tests/db/         SQL checks, each run on a new in-memory database
sql/              the sample shop database and the check queries
java-testng/      the Java version: page objects, TestNG tests, testng.xml, pom.xml
data/             test data for data-driven tests
postman/          Postman collection (variables, chained requests, tests on every request)
docs/             test plan, manual test cases, bug reports, test report
config.py         URLs (can be set with UI_BASE_URL / API_BASE_URL), demo users, timeout
conftest.py       browser fixture (headless by default) + screenshot on failure
```

## Run it
```bash
python -m venv .venv
.venv\Scripts\activate            # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
pytest                            # all tests, headless Chrome; report: reports/report.html
pytest -m api                     # only API tests
pytest -m db                      # only the SQL checks (no internet needed)
pytest -m smoke                   # only the most important checks
pytest -m ui --browser firefox    # UI tests in Firefox
pytest -m ui --headed             # watch the browser
ruff check .                      # lint
npx newman run postman/restful-booker.postman_collection.json
cd java-testng && mvn test        # the Java tests (needs JDK 17+ and Maven)
```
Needs Python 3.11+ and Google Chrome. Selenium Manager downloads the matching driver by itself.

## Tools
Python 3.11 · Selenium 4.52 · PyTest 9.2 · pytest-html · requests · jsonschema · Ruff · SQL (SQLite) · Java 17 · TestNG 7.13 · Maven · Postman / Newman · GitHub Actions
