# Test cases

Manual test cases written first, then automated. "Auto" points to the test that runs it.

## UI: www.saucedemo.com
| ID | Title | Steps (short) | Expected | Priority | Auto |
|---|---|---|---|---|---|
| TC-LOGIN-01 | Valid login | standard_user / secret_sauce, Login | Products page opens | High | test_login[TC-LOGIN-01] |
| TC-LOGIN-02 | Locked-out user | locked_out_user / secret_sauce | "Sorry, this user has been locked out." | High | test_login[TC-LOGIN-02] |
| TC-LOGIN-03 | Wrong password | standard_user / wrong | "Username and password do not match..." | High | test_login[TC-LOGIN-03] |
| TC-LOGIN-04 | Empty username | (empty) / secret_sauce | "Username is required" | Medium | test_login[TC-LOGIN-04] |
| TC-LOGIN-05 | Empty password | standard_user / (empty) | "Password is required" | Medium | test_login[TC-LOGIN-05] |
| TC-SEC-01 | Page needs login | Open /inventory.html without login | Sent back to login with an error | High | test_logged_out_user_cannot_open_inventory |
| TC-SEC-02 | Logout | Log in, Menu > Logout, open /inventory.html | Login page, then an error instead of products | High | test_logout_ends_the_session |
| TC-INV-01..04 | Sorting | Sort A-Z, Z-A, price low-high, high-low | List is in that order | Medium | test_sorting[...] |
| TC-CART-01 | Cart badge | Add 2 products, remove 1 | Badge shows 2, then 1 | High | test_add_and_remove_updates_cart_badge |
| TC-INV-05 | Product images | Look at all products | 6 different images | Low | test_every_product_has_its_own_image |
| TC-CART-02 | Remove in the cart | Add 2 products, open cart, remove 1 | Only the other product is left | Medium | test_remove_item_on_the_cart_page |
| TC-E2E-01 | Purchase | Add 2 products, checkout, fill form, finish | Item total $39.98, total = item total + tax, "Thank you for your order!" | High | test_end_to_end_purchase |
| TC-CHK-01..03 | Form validation | Leave first name / last name / postal code empty | Matching "... is required" error | Medium | test_checkout_form_requires_every_field[...] |

## API: restful-booker.herokuapp.com
| ID | Title | Request | Expected | Auto |
|---|---|---|---|---|
| TC-API-01 | Health check | GET /ping | 201 | test_health_check |
| TC-API-02 | Create booking | POST /booking | 200, id returned, body echoed | test_create_booking_returns_what_was_sent |
| TC-API-03 | Read booking | GET /booking/{id} | 200, correct data, < 5 s | test_get_booking |
| TC-API-04 | Full update | PUT /booking/{id} with token | 200, new values | test_full_update_with_token |
| TC-API-05 | Partial update | PATCH /booking/{id} with token | 200, only that field changes | test_partial_update_with_token |
| TC-API-06 | Delete | DELETE then GET | 201, then 404 | test_delete_then_get_returns_404 |
| TC-API-07 | Update without token | PUT without token | 403 | test_update_without_token_is_forbidden |
| TC-API-08 | Wrong password | POST /auth wrong password | "Bad credentials", no token | test_auth_with_wrong_password_gives_no_token |
| TC-API-09 | Unknown id | GET /booking/999999999 | 404 | test_unknown_booking_returns_404 |
| TC-API-10 | Unsupported Accept header | GET /booking/{id}, Accept: text/html | 418 | test_unsupported_accept_header_is_rejected |
| TC-API-11 | Response schema | GET /booking/{id} | All required fields, correct types, dates as YYYY-MM-DD | test_booking_matches_the_schema |
| TC-API-12 | Filter by name | GET /booking?firstname=..&lastname=.. | 200, the new booking is in the list | test_filter_by_name_finds_the_booking |
| TC-API-13 | Create without a required field | POST /booking without firstname / totalprice / bookingdates | 400 (fails: BUG-004) | test_bug004_missing_field_is_a_client_error[...] |
| TC-API-14 | Delete unknown id | DELETE /booking/999999999 with token | 404 (fails: BUG-005) | test_bug005_delete_unknown_booking |

## Database: `sql/shop.sql`
The sample shop database has five mistakes planted in it. Each check is one query in `sql/checks.sql`.

| ID | Title | What the query finds | Expected | Auto |
|---|---|---|---|---|
| TC-DB-01 | Duplicate customers | The same e-mail address on two customers | ravi@example.com, 2 customers | test_check_finds_the_wrong_rows[duplicate_emails...] |
| TC-DB-02 | Order without a customer | Orders whose customer does not exist | Order 103 | test_check_finds_the_wrong_rows[orders_without_customer...] |
| TC-DB-03 | Empty order | Orders with no items | Order 105 | test_check_finds_the_wrong_rows[orders_without_items...] |
| TC-DB-04 | Wrong total | Order total differs from the sum of its items | Order 104: 50 instead of 25.98 | test_check_finds_the_wrong_rows[total_differs_from_items...] |
| TC-DB-05 | Wrong dates | Orders shipped before they were placed | Order 102 | test_check_finds_the_wrong_rows[shipped_before_ordered...] |
| TC-DB-06 | No false alarms | Run all checks after the mistakes are repaired | No rows | test_checks_are_quiet_when_the_data_is_correct |

## Java: `java-testng`
TC-LOGIN-01 to 05, sorting by price and TC-CART-01 are also automated in Java with TestNG
(`LoginTest`, `ProductsTest`), to show the same page-object design in a second language.
