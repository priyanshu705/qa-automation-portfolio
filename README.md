# QA Automation Portfolio

UI and API test automation for two public practice applications, written as a personal learning project:

- **UI:** [Sauce Demo](https://www.saucedemo.com) (an online shop made for automation practice) with **Python,
  Selenium WebDriver and PyTest**, using the **Page Object Model** and **data-driven** tests.
- **API:** [Restful-Booker](https://restful-booker.herokuapp.com/apidoc/index.html) with **PyTest + requests**
  and a **Postman** collection (run with **Newman**).
- **CI:** every push runs all tests on **GitHub Actions** and stores the HTML report.

| | Count |
|---|---|
| Automated UI tests | 16 (+3 known-bug checks) |
| Automated API tests | 10 |
| Postman requests / assertions | 8 / 13 |
| Manual test cases | [docs/test-cases.md](docs/test-cases.md) |
| Bugs found and reported | 3: [docs/bug-reports.md](docs/bug-reports.md) |

## What is tested
- **Login:** valid user, locked-out user, wrong password, empty fields (5 cases from `data/login_cases.json`),
  and that the products page cannot be opened without logging in.
- **Products:** sorting by name and price (4 orders), add/remove items and the cart badge, product images.
- **Checkout:** a full purchase end to end (item total checked) and required-field validation (3 cases).
- **API:** health check, create / read / full update / partial update / delete, response time, and negative
  cases: update without a token (403), wrong password, unknown id (404), wrong `Accept` header (418).
- **Bugs:** the `problem_user` account has defects on purpose. Three were found by tests and written up as bug
  reports. Those tests are `xfail(strict=True)`: green while the bug exists, red the day it is fixed.

## Project structure
```
pages/            Page Objects: one class per page, all locators live here
  base_page.py    explicit waits and shared actions (no time.sleep)
tests/ui/         Selenium tests (login, products, checkout, known bugs)
tests/api/        API tests + fixtures (session, auth token, booking created and cleaned up per test)
data/             test data for data-driven tests
postman/          Postman collection (variables, chained requests, tests on every request)
docs/             manual test cases and bug reports
config.py         URLs, demo users, timeout
conftest.py       browser fixture (headless by default) + screenshot on failure
```

## Run it
```bash
python -m venv .venv
.venv\Scripts\activate            # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
pytest                            # all tests, headless Chrome; report: reports/report.html
pytest -m api                     # only API tests
pytest -m smoke                   # only the most important checks
pytest -m ui --headed             # watch the browser
npx newman run postman/restful-booker.postman_collection.json
```
Needs Python 3.11+ and Google Chrome. Selenium Manager downloads the matching driver by itself.

## Tools
Python 3.11 · Selenium 4.52 · PyTest 9.2 · pytest-html · requests · Postman / Newman · GitHub Actions
