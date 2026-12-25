"""Database checks: every query in sql/checks.sql must find the mistake planted in sql/shop.sql, and only that one."""

import re
import sqlite3
from pathlib import Path

import pytest

SQL = Path(__file__).parents[2] / "sql"
CHECKS = dict(re.findall(r"-- check: (\w+)\n(.*?;)", (SQL / "checks.sql").read_text(encoding="utf-8"), re.DOTALL))

pytestmark = pytest.mark.db


@pytest.fixture
def shop():
    """A new in-memory database for every test, so no test depends on another one."""
    connection = sqlite3.connect(":memory:")
    connection.executescript((SQL / "shop.sql").read_text(encoding="utf-8"))
    yield connection
    connection.close()


@pytest.mark.parametrize("check, wrong_rows", [
    ("duplicate_emails", [("ravi@example.com", 2)]),
    ("orders_without_customer", [(103,)]),
    ("orders_without_items", [(105,)]),
    ("total_differs_from_items", [(104, 50, 25.98)]),
    ("shipped_before_ordered", [(102, "2026-11-05", "2026-11-03")]),
])
def test_check_finds_the_wrong_rows(shop, check, wrong_rows):
    assert shop.execute(CHECKS[check]).fetchall() == wrong_rows


def test_checks_are_quiet_when_the_data_is_correct(shop):
    """After the mistakes are repaired no check may report anything: a check that always fires is useless."""
    shop.executescript("""
        DELETE FROM customers WHERE id = 3;
        UPDATE orders SET customer_id = 1 WHERE id = 103;
        UPDATE orders SET total = 25.98 WHERE id = 104;
        UPDATE orders SET shipped_on = '2026-11-06' WHERE id = 102;
        DELETE FROM orders WHERE id = 105;
    """)
    assert {name: shop.execute(query).fetchall() for name, query in CHECKS.items()} == {name: [] for name in CHECKS}
