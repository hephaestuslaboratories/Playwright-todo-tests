# Playwright Todo Tests

![Playwright Tests](https://github.com/hephaestuslaboratories/Playwright-todo-tests/actions/workflows/tests.yaml/badge.svg)

Automated UI tests for the [TodoMVC demo app](https://demo.playwright.dev/todomvc/) using **Python**, **pytest**, and **Playwright**, run in CI with **GitHub Actions** on every push.

## What's tested
- Adding todos and verifying they appear in the list
- Completing specific todos (targeted by row text) and verifying the item counter

## Run locally
```
python -m venv pw
pw\Scripts\activate
pip install -r requirements.txt
playwright install chromium
pytest --headed
```

## CI
Tests run headless on Ubuntu via `.github/workflows/tests.yaml`.