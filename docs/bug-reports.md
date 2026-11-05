# Bug reports

Found by the automated tests in `tests/ui/test_problem_user.py` on www.saucedemo.com, logged in as
`problem_user` (a demo account that has bugs on purpose). Environment for all three: Windows 11, Chrome 138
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
