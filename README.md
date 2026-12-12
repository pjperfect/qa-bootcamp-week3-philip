# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder           | What it's for                                                                                                                                                                              |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `data/`          | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items).                                                                                       |
| `sql/`           | Your SQL queries go here.                                                                                                                                                                  |
| `python_basics/` | Your Python practice scripts go here.                                                                                                                                                      |
| `src/`           | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/`         | Your pytest tests. `test_setup.py` checks your environment is ready.                                                                                                                       |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

The current suite contains 47 test cases, with 35 passed and 12 expected failures. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

## Day 12 — SQL and Python

| File                            | Description                                                                                                      |
| ------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `sql/data-quality.sql`          | SQL queries checking the five data quality rules and the optional stretch exercise.                              |
| `python_basics/dictionaries.py` | Demonstrates creating, accessing, updating and removing dictionary items.                                        |
| `python_basics/functions.py`    | Demonstrates functions, default parameters, return values and lambda functions.                                  |
| `python_basics/conditionals.py` | Demonstrates conditional statements, comparison, logical, membership and identity operators.                     |
| `src/profile_validator.py`      | Recreates the Week 2 TypeScript profile validator in Python, handling missing settings and notifications safely. |

## Day 13 — pytest

### How to run the tests

Activate the virtual environment:

```bash
source venv/bin/activate
```

Run the full test suite:

```bash
pytest -v
```

### Files

| File                              | Description                                                                 |
| --------------------------------- | --------------------------------------------------------------------------- |
| `python_basics/api_request.py`    | Sends a GET request and prints the status code and total product count.     |
| `src/pytest_basics.py`            | Functions used in the pytest code-along.                                    |
| `tests/test_pytest_basics.py`     | Basic assertions, exception handling and parametrized tests.                |
| `tests/test_profile_validator.py` | Parametrized tests covering four notification settings scenarios.           |
| `tests/test_api.py`               | Verifies the products response status, total, name and price fields.        |
| `tests/conftest.py`               | Fixtures for cart creation and cleanup, and database connection management. |
| `tests/test_cart.py`              | Verifies adding a product and rejecting a missing quantity.                 |
| `tests/test_shop_data.py`         | Automated checks for the first two SQL data quality rules.                  |

### Known failures

Full test run: 20 passed, 2 failed.

- `test_every_order_has_a_customer`: 3 orders reference non-existent customers.
- `test_no_two_customers_share_an_email_address`: 2 duplicate email groups, each containing 2 customers.

Both failures are product problems caused by known data quality
defects, confirmed by the manual SQL checks performed on Day 12.

## Day 14 — AI Testing and Evaluation

- `pytest` runs the regression tests in `tests/`.
- `pytest experiments/` runs the chatbot evaluation experiments.

The initial support agent test run resulted in 7 passed and 9 failed tests due to known defects in the agent.

## Day 15 — Capstone

### How to run the tests

Run the full regression suite and display expected failure reasons:

```bash
pytest -rx
```

### Files

| File                              | Description                                                             |
| --------------------------------- | ----------------------------------------------------------------------- |
| `tests/test_setup.py`             | Verifies the test environment is ready.                                 |
| `tests/test_agent.py`             | Verifies tool calls, tool arguments, order statuses and maximum steps.  |
| `tests/test_capstone_api.py`      | Verifies cart quantity updates, invalid quantities and product removal. |
| `tests/test_capstone_database.py` | Checks for invalid order item quantities and negative product stock.    |

### Known failures

Full test run: 35 passed, 12 xfailed.

| Test file                   | Expected failures | Reason                                                                                                                        |
| --------------------------- | ----------------: | ----------------------------------------------------------------------------------------------------------------------------- |
| `test_agent.py`             |                 9 | Unauthorised refunds and cancellations, incorrect tool arguments, unexpected order status changes and unnecessary tool calls. |
| `test_shop_data.py`         |                 2 | Three orders reference nonexistent customers and two duplicate customer email groups exist.                                   |
| `test_capstone_database.py` |                 1 | Four order items have quantities below 1.                                                                                     |

All known failures are marked with `xfail` and `strict=True`.

With `strict=True`, an unexpected pass is treated as a failure,
alerting us to investigate whether the known defect has been fixed
and the xfail marker should be removed.
