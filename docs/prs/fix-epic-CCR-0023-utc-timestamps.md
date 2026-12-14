# PR: fix(epic-CCR-0023): make every OKX timestamp UTC-aware so price freshness checks are right

> Branch: `fix/epic-CCR-0023-utc-timestamps` · Programme milestone: `market-data-paths`

## Summary

Candles, tickers, trades, order books and instrument dates were parsed with `datetime.fromtimestamp(ms / 1000)`,
which gives a naive datetime in the machine's local time. On a host not set to UTC every timestamp was hours off,
and comparing it with an aware time raised. The Pricing Oracle judges freshness on `event_time` (TSE delivery paths
v0.2.0, PSAS BI-04), so it needs real UTC times. All now parse with `tz=UTC`. Date-range inputs to the candle and
funding-rate services and the CLI go through `core.time.as_utc` (a naive value is taken as UTC), so mixed
comparisons cannot fail.

## Tests

108 unit tests pass. New `tests/unit/test_utc_timestamps.py` runs under `TZ=Asia/Tokyo` to prove the result does not
depend on the host zone. The 11 existing ruff findings are unchanged; none are in the changed lines.

## Risk

Callers that compared these timestamps with naive datetimes must pass aware ones (or naive UTC to the services,
which now normalise).
