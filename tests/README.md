# Testing Guidelines

## Tools
- Use `pytest` and `unittest` for all tests
- Aim for >90% code coverage (use `pytest-cov`)

## Structure
- Place all tests in `tests/` directory
- Name test files as `test_*.py`
- Separate unit and integration tests if needed

## Example
See `test_tiktoken.py` for a sample unit test.

## Running Tests
```bash
pytest --cov=src tests/
```

## Coverage Report
- HTML report: `pytest --cov=src --cov-report=html tests/`

## CI
- Integrate tests in GitHub Actions pipeline

---
For more, see CONTRIBUTING.md
