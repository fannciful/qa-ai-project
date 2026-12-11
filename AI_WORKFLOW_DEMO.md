# Proof of work — Gemini migration

Original Mac execution (user screenshots): 6 passed in 5.21s; API 5 passed in 0.64s; UI 1 passed in 2.90s; Allure 100%. Tests unchanged in migration.

## Live demonstration (pending user execution)
1. `/gen-test Refactor all existing API cases using test-design; add non-integer cart quantities and preserve assertions.` Save actual diff and pytest output.
2. `/review-qa tests/api/test_store.py` Save actual review.
3. `/analyze-fail demo/failure.log` Save actual triage; the input is simulated.
4. `python demo/check_hooks.py --verify` Save actual output.
5. Ask Gemini to delegate to qa-reviewer and test-implementer; save actual delegation output.
6. Push to GitHub; save Actions result.

## Example test design (prepared, not a live Gemini output)
Equivalence classes: integer 1..10 accepted; outside range and non-integer rejected. Boundary values: 0,1,10,11. Decision table: integer AND in range -> 201; otherwise 400.

## Example Jira report (simulated)
Summary: Cart accepts invalid quantity (hypothesis from demo log). Steps: POST /cart with invalid quantity as in log. Actual: see demo/failure.log. Expected: 400. Severity: Major (provisional). Priority: Medium (provisional). Classification: possible product defect; reproduce before confirmation.
