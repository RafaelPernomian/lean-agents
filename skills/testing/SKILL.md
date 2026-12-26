---
name: testing
description: Use when adding or improving automated tests: choosing what to test, writing tests that fail for the right reason, and keeping the suite fast and trustworthy.
---

# Testing

## Use when
- New feature or bug fix needs coverage.
- The suite is slow, flaky or nobody trusts it.
- AI-generated code needs an independent check.

## Inputs
- The behavior contract: spec, issue or done criterion.
- Existing test setup and how to run it.
- The riskiest paths: money, auth, data loss, external input.

## Workflow
1. Test behavior, not implementation: inputs and observable outputs, so refactors do not break tests that should still pass.
2. Cover the contract: happy path, boundary values, empty and invalid input, error handling.
3. One reason to fail per test, with a name that states the scenario and expectation.
4. Make tests deterministic: no real clock, network or randomness without control; seed or fake them.
5. Keep the fast suite fast. Slow integration tests are labeled and run separately, not deleted.
6. Prove each new test can fail: break the code or revert the fix and watch it go red.
7. Treat flaky tests as bugs: quarantine with an owner and a deadline, never retry-until-green in silence.

## Output
Tests added with the scenarios they cover, suite runtime before and after, and any quarantined flaky tests with owner and deadline.

## Pitfalls
- Tests that mirror the implementation and pass even when behavior is wrong.
- Mocking everything, so the test verifies the mocks.
- Coverage percentage as the goal instead of risk coverage.
- Sleeping in tests instead of controlling time.

## Done when
- New tests fail without the change and pass with it.
- Suite is deterministic across repeated runs.
- Runtime is measured and acceptable for the workflow.
