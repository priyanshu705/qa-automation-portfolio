# Study guide: be able to explain every part of this project

Interviewers open your GitHub and ask "walk me through this". Go through these in order; for each, be able to
answer the questions out loud without looking.

## Day 1: run it and read the structure
- Run `pytest -m ui --headed` and watch Chrome. Then open `reports/report.html`.
- Read `README.md`, `config.py`, `conftest.py`.
- Questions: What is a fixture? What does `yield` do in the `driver` fixture? Why headless by default?
  How does a screenshot get attached when a test fails (`pytest_runtest_makereport`)?

## Day 2: Page Object Model
- Read `pages/base_page.py`, `pages/login_page.py`, `pages/inventory_page.py`.
- Questions: Why keep locators in page classes and not in tests? What happens when the site changes a locator?
  Why `WebDriverWait` + expected conditions instead of `time.sleep`? Difference between implicit and explicit wait?
  Why `data-test` attributes are the best locators. CSS vs XPath: when would you use XPath?

## Day 3: the UI tests
- Read `tests/ui/test_login.py`, `test_inventory.py`, `test_checkout.py`.
- Questions: How does `@pytest.mark.parametrize` make data-driven tests? Where does the login data come from?
  What is an end-to-end test and why only one or two of them? What are markers (`-m smoke`) for?
- Exercise: add a new login case to `data/login_cases.json` and run it.

## Day 4: bugs and xfail
- Read `tests/ui/test_problem_user.py` and `docs/bug-reports.md`.
- Questions: What is `xfail(strict=True, raises=AssertionError)` and why strict? Severity vs priority for each of
  the three bugs. How would you report BUG-003 in Jira? Reproduce BUG-003 by hand in the browser.

## Day 5: API testing
- Read `tests/api/conftest.py` and `test_booking_api.py`. Import the Postman collection into Postman and run it.
- Questions: Status codes 200, 201, 400, 401, 403, 404, 418, 500. PUT vs PATCH. How is the token passed here (a
  cookie)? Why delete the booking after each test? What are negative tests? How do Postman variables chain
  requests (`pm.collectionVariables.set`)?

## Day 6: CI
- Read `.github/workflows/tests.yml`. After you upload the project, open the Actions tab on GitHub.
- Questions: What is CI? When does this workflow run? Where do you find the report of a failed run?

## Day 7: say it in 60 seconds
"I built a portfolio project with Python, Selenium and PyTest using the Page Object Model on Sauce Demo:
login (data-driven), sorting, cart and a full checkout, with screenshots on failure and an HTML report. I also
test the Restful-Booker API with PyTest and Postman, including auth and negative cases. The tests found three
bugs on the problem_user account, which I wrote up as bug reports, and everything runs on GitHub Actions."

## Honesty rule
This is a personal project. On your resume put it under **Projects**, not under the internship.
