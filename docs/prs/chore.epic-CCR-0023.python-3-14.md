# chore.epic-CCR-0023.python-3-14

**Epic:** CCR-0023. Pushed as `claude/project-thread-n3t774`.

## Summary

Nothing in the project needs Python 3.13. The minimum is 3.14.11 because earlier 3.14 releases can report one TLS
connection's error on another. A check that provokes the fault hit 60 of 60 healthy connections on 3.14.6 and 0 of
60 on 3.14.11.

- `pyproject.toml` requires Python 3.14.11, and ruff targets 3.14.
- Nine type hints lose their quotes, which 3.14 no longer needs.

Local environments on 3.13 can no longer install this package. Create `py314_financial_data` from conda-forge; the
default conda channel stops at 3.14.6.

## Testing

On 3.14.11: 119 tests pass, without the integration tests, which need OKX's live API. The 11 ruff findings and 14
unformatted files were there before.

## Risk / rollback

Revert to roll back.
