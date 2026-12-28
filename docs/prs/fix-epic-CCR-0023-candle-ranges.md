# PR: fix(epic-CCR-0023): return the candles inside a requested date range

> Programme milestone: real market data, build step 1

## Summary

A request for candles between two dates always came back empty, so the Pricing Oracle has had no working second source
for BTC, ETH and SOL history. OKX's `after` means "earlier than" and its `before` means "newer than", and the client sent
them the other way round. The same fault is fixed in funding-rate history.

Older ranges now use OKX's history endpoint, because the ordinary one serves only about the latest 1,440 candles. The
start of a range is inclusive and the end is exclusive.

## Testing

New tests run the service against a fake server that pages the way OKX does. Checked against live OKX on 2026-12-28: the
old request returned nothing and the new ones returned every hour asked for.

## Risk / rollback

`before` and `after` on the candle and funding commands keep their documented meaning; only the values sent to OKX
change. A caller that swapped them to get around the fault must swap them back. Revert the commit to roll back.
