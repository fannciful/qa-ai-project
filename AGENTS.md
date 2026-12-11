# TechStore QA context
Local demo app: app.py; API tests: tests/api; UI tests: tests/ui; POM: pages; fixtures: conftest.py. Python, pytest, requests, Selenium, Allure, Ruff.
Run `python -m pytest --alluredir=allure-results`; API only: `python -m pytest -m "not ui"`; report: `allure serve allure-results`. Run `python -m ruff check .` before completion. Never commit secrets, disable hooks, weaken assertions or modify app.py to make tests pass. Use scoped rules and skills. Report actual evidence, not imagined executions. Chrome is required for UI. Activate .venv before starting Claude Code.
