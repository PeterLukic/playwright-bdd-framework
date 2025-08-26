# Playwright Python BDD Framework

This is a BDD (Behavior-Driven Development) test framework using Playwright with Python.

## Prerequisites

1. Python 3.7 or higher
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Install Playwright browsers:
   ```bash
   playwright install
   ```

## Project Structure

```
├── features/                 # BDD feature files
│   └── login.feature         # Login feature scenarios
├── step_definitions/         # Step implementations
│   └── login_steps.py        # Login step definitions
├── pages/                    # Page Object Model classes
│   └── page_login.py         # Login page object
├── utils/                    # Utility files
│   └── settings.py           # Configuration settings
├── conftest.py               # Pytest configuration
└── pytest.ini                # Pytest configuration
```

## How to Run Tests

### Run all BDD tests
```bash
pytest step_definitions/ -v
```

### Run a specific feature file
```bash
pytest step_definitions/login_steps.py -v
```

### Run with HTML report
```bash
python -m pytest step_definitions/ -v --html=reports/report.html --self-contained-html -n auto
```

## Configuration

The framework is configured through:
- `pytest.ini`: Pytest configuration including BDD settings
- `conftest.py`: Pytest fixtures for browser and page setup
- `utils/settings.py`: Application URLs and test credentials

## Fixes Applied

1. Fixed typo in login button selector in `pages/page_login.py`
2. Improved assertion in step definitions to be more flexible with URL matching
3. Added wait for login button to be visible before clicking