# AI-Native QA Repository — Gemini CLI

macOS: `python3 -m venv .venv`, `source .venv/bin/activate`, `pip install -r requirements.txt`.
Install Chrome and Allure (`brew install allure`). Run `python -m pytest -v --alluredir=allure-results --clean-alluredir`, then `allure serve allure-results`.
Install Gemini CLI: `npm install -g @google/gemini-cli`. Run `gemini` from this directory and select Google login if available. Free access depends on account/quota. Trust only this reviewed project. Do not use YOLO mode.

`GEMINI.md` imports AGENTS.md and scoped rules. Commands: `/gen-test`, `/review-qa`, `/analyze-fail`. Skills: test-design, failure-triage, bdd-gherkin. Local agents are experimental; CI and agents are the chosen integrations. Hooks use JSON protocol; AfterTool reports errors but cannot undo writes. AfterAgent rejects failed verification. Security regex is a limited guard, not a sandbox. Run `python demo/check_hooks.py --verify` to reproduce checks independently. GitHub Actions runs Ruff, hook smoke checks and pytest, uploads Allure results.

See AI_WORKFLOW_DEMO.md for actual vs pending evidence.
