# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## Week 3 Day 12

- `sql/data-quality.sql` contains checks for orphaned records, duplicate customer emails, invalid quantities or stock, and orders without items.
- `python_basics/` contains practice scripts covering Python variables, collections, functions, and classes.
- `src/profile_validator.py` checks whether a user's profile settings enable notifications.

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

You should see `1 passed`. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

## Week 3 – Day 13: Pytest and API Testing

### What I worked on

- Practised pytest fundamentals, assertions, and parametrized tests.
- Tested a Python profile notification validator against valid and invalid inputs.
- Used Python Requests to test the Practice Software Testing API.
- Created cart API tests covering product addition and missing quantity validation.
- Implemented a pytest fixture to create carts and automatically delete them during teardown, including when a test fails.
- Created a read-only SQLite fixture for database testing.
- Automated two database data-quality checks.

### Test coverage

| Test file | Coverage |
|---|---|
| `tests/test_pytest_basics.py` | Pytest fundamentals |
| `tests/test_profile_validator.py` | Profile validator test cases |
| `tests/test_api.py` | Products API response |
| `tests/test_cart.py` | Cart creation, product addition, validation and cleanup |
| `tests/test_shop_data.py` | Orphan orders and duplicate customer emails |

### Running the tests

Run all tests:

```bash
pytest -v
```

Run API tests:

```bash
pytest -v tests/test_api.py tests/test_cart.py
```

Run database data-quality tests:

```bash
pytest -v tests/test_shop_data.py
```

### Known data-quality failures

Two database tests are expected to fail against the supplied database:

1. **Orphan orders:** 3 orders reference customer IDs that do not exist.
2. **Duplicate customer emails:** 2 duplicate email groups affect 4 customer records.

These failures expose existing database data-integrity problems rather than errors in the test queries.
## Running Tests

Run the regression tests in the `tests/` directory:

```bash
pytest
```

Run today's experiments separately:

```bash
pytest experiments/
```

## Running the Tests

To run the full test suite, execute:

```bash
pytest -rx
```

The `-rx` option displays the reasons for tests marked as expected failures (XFAIL).

## Test Coverage

The test suite covers the following areas:

- `test_agent.py`: Tests support-agent tool selection, arguments, order statuses, and number of steps.
- `test_api.py`: Tests API behaviour.
- `test_capstone_api.py`: Tests cart creation, retrieval, and adding products with different quantities.
- `test_capstone_database.py`: Checks database referential integrity and product stock.
- `test_cart.py`: Tests cart functionality.
- `test_profile_validator.py`: Tests profile validation.
- `test_pytest_basics.py`: Covers pytest fundamentals.
- `test_setup.py`: Checks test environment setup.
- `test_shop_data.py`: Checks shop database integrity, including customer references and unique email addresses.

## Expected Failures (XFAIL)

Some tests are marked with `pytest.mark.xfail(strict=True)` because they identify known defects in the system.

### Support Agent Defects

- **Delivered order cancellation:** Requesting cancellation of a delivered order triggers an unauthorized refund.
- **Order status lookup:** Checking the status of an order triggers an unauthorized cancellation and changes its status.

### Database Integrity Defects

- **Orphan orders:** Three orders reference customer IDs that do not exist in the customers table.
- **Duplicate customer emails:** Multiple customer records share the same email address, violating the unique-email rule.

### Why `strict=True` Is Used

Using `strict=True` ensures that an unexpected pass (XPASS) is treated as a test failure. If a known defect is fixed, the test result will alert us to review and remove the XFAIL marker.

Expected failures are not ignored or deleted. Their assertions remain active so they can detect when the underlying defects are resolved.