# agent-delivery-lab

**Throwaway fixture repository.** It exists so the Autonomus System delivery layer can be tested against a real
GitHub remote: branches, pull requests, required checks, protected `main`, and merge/rollback behaviour.

- **No production code, no secrets, no customer data.**
- Safe to delete and recreate at any time.
- Deliberately tiny (one module, one test file) so that a failed test is about the *flow*, not the code.

## Layout

```text
labcalc.py                 # two trivial functions
tests/test_labcalc.py      # two passing tests
conftest.py                # makes the repo root importable by pytest
.github/workflows/ci.yml   # the required status check ("ci")
```

## Rules in force

`main` is protected by a repository ruleset:

- changes arrive through a pull request (zero required approvals, so a single owner is not locked out);
- the `ci` status check must pass;
- no force-push, no deletion;
- administrators are included, so the rule cannot be bypassed accidentally.

## Why it exists

| Experiment | What it exercises here |
|---|---|
| EXP-017 | replay the same push/PR effect; assert exactly one branch state and one pull request |
| EXP-020 | confirm branch protection/rulesets are available and enforced on a public GitHub Free repo |
| E3 delivery slice | create branch → commit → push → PR → checks → human-approved merge → verify |

Do not add real project code here. When the platform needs a real target, it gets its own repository.

## Smoke test log

- 2026-11-29: branch, PR, required check and merge path exercised during setup.

