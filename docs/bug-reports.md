# Bug reports

BUG-001 to 003 were found by the automated tests in `tests/ui/test_problem_user.py` on www.saucedemo.com, logged in
as `problem_user` (a demo account that has bugs on purpose). BUG-004 and 005 are in the Restful-Booker API
(`tests/api/test_booking_api.py`). Environment for BUG-001 to 003: Windows 11, Chrome 138
(headless), Selenium 4.52, PyTest 9.2, 5 Nov 2026. Each test is marked `xfail(strict=True)`: the suite stays green
while the bug exists and turns red when it is fixed, so the report can be closed.

---

## BUG-001: Every product shows the same image
| Field | Value |
|---|---|
| Severity | Medium (wrong content; the user can still buy) |
| Priority | High (first thing every shopper sees) |
| Area | Products page |
| Test | `test_bug001_product_images` |

**Steps**
1. Open https://www.saucedemo.com and log in as `problem_user` / `secret_sauce`.
2. Look at the product images on the Products page.

**Expected:** each of the 6 products shows its own picture.
**Actual:** all 6 products show the same image (`sl-404-...jpg`, a dog picture).
**Evidence:** the test collects the `src` of every product image: 6 images, 1 distinct source.

![Products page as problem_user: every product shows the same dog picture](images/bug-001-same-image.png)

---

## BUG-002: Sorting "Name (Z to A)" does not change the order
| Field | Value |
|---|---|
| Severity | Medium (feature does not work) |
| Priority | Medium |
| Area | Products page, sort dropdown |
| Test | `test_bug002_sort_z_to_a` |

**Steps**
1. Log in as `problem_user`.
2. Choose "Name (Z to A)" in the sort dropdown.

**Expected:** products listed from Z to A ("Test.allTheThings() T-Shirt (Red)" first).
**Actual:** the order stays A to Z ("Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Bolt T-Shirt"...).
The same check passes for `standard_user` (`test_sorting[za-names-True]`), so the defect is specific to this account.

---

## BUG-003: Typing in "Last Name" overwrites "First Name"
| Field | Value |
|---|---|
| Severity | High (checkout cannot be completed with correct data) |
| Priority | High (blocks purchase) |
| Area | Checkout: Your Information form |
| Test | `test_bug003_last_name_field` |

**Steps**
1. Log in as `problem_user`, add "Sauce Labs Backpack" to the cart, open the cart, press Checkout.
2. Type `Asha` in First Name.
3. Type `Verma` in Last Name.

**Expected:** First Name = `Asha`, Last Name = `Verma`.
**Actual:** Last Name stays empty and First Name changes to `a` (each key typed into Last Name replaces the
First Name value, so only the last letter remains).

![Checkout form after typing Asha and Verma: First Name shows only the letter a, Last Name is empty](images/bug-003-last-name.png)

---

## BUG-004: Creating a booking without a required field returns 500
| Field | Value |
|---|---|
| Severity | Medium (no data is damaged, but the client is told that the server broke) |
| Priority | Medium |
| Area | API, `POST /booking` |
| Test | `test_bug004_missing_field_is_a_client_error` (3 cases: `firstname`, `totalprice`, `bookingdates`) |

**Steps**
1. Send `POST /booking` with a valid JSON body, but leave out `firstname`.

**Expected:** `400 Bad Request`, because the mistake is in the request.
**Actual:** `500 Internal Server Error`. `PUT /booking/{id}` answers the same mistake with 400, so the API is also
inconsistent.

---

## BUG-005: Deleting a booking that does not exist returns 405
| Field | Value |
|---|---|
| Severity | Low |
| Priority | Low |
| Area | API, `DELETE /booking/{id}` |
| Test | `test_bug005_delete_unknown_booking` |

**Steps**
1. Get a token with `POST /auth`.
2. Send `DELETE /booking/999999999` with the token.

**Expected:** `404 Not Found`, as `GET` on the same id returns.
**Actual:** `405 Method Not Allowed`, although DELETE is allowed on this address.
