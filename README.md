# Restful-Booker API Testing

API tests for the practice service https://restful-booker.herokuapp.com covering CRUD, auth and validation.

**Stack:** Python, Requests, PyTest, Postman, Newman, GitHub Actions

## Run
```bash
pip install -r requirements.txt
pytest -v -rxX --html=reports/report.html --self-contained-html
pytest -m smoke          # critical checks only
python scripts/make_test_cases.py
```

Postman: import the file in `postman/`, or run `npx newman run postman/restful-booker.postman_collection.json`.

## Contents
- `tests/` automated tests
- `docs/` test plan, test cases (CSV), bug report template
- `.github/workflows/` runs the tests on every push and saves the report

`XFAIL` in the results means a known defect: the test states the expected behaviour and the app does not meet it.
