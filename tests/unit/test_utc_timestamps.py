"""Every timestamp parsed from OKX is UTC-aware, whatever the machine's local time zone."""

from __future__ import annotations

import os
import time
from collections.abc import Iterator
from datetime import UTC, datetime, timedelta, timezone

import pytest

from okx_client_gw.core.time import as_utc
from okx_client_gw.domain.models.candle import Candle
from okx_client_gw.domain.models.ticker import Ticker

MS = "1765702800000"  # 2025-12-14T09:00:00Z
EXPECTED = datetime(2025, 12, 14, 9, 0, tzinfo=UTC)


@pytest.fixture(autouse=True)
def far_from_utc() -> Iterator[None]:
    """Run under a non-UTC local zone, where a naive conversion would be hours off."""
    old = os.environ.get("TZ")
    os.environ["TZ"] = "Asia/Tokyo"
    time.tzset()
    yield
    if old is None:
        del os.environ["TZ"]
    else:
        os.environ["TZ"] = old
    time.tzset()


def test_candle_time_is_utc() -> None:
    candle = Candle.from_okx_array(
        [MS, "1", "2", "0.5", "1.5", "10", "15", "15", "1"], timedelta(hours=1)
    )
    assert candle.timestamp == EXPECTED
    assert candle.timestamp.utcoffset() == timedelta(0)


def test_ticker_time_is_utc() -> None:
    fields = {
        "instId": "BTC-USDT",
        "instType": "SPOT",
        "last": "1",
        "lastSz": "1",
        "askPx": "1.1",
        "askSz": "1",
        "bidPx": "0.9",
        "bidSz": "1",
        "open24h": "1",
        "high24h": "1",
        "low24h": "1",
        "volCcy24h": "1",
        "vol24h": "1",
        "ts": MS,
        "sodUtc0": "1",
        "sodUtc8": "1",
    }
    ticker = Ticker.from_okx_dict(fields)
    assert ticker.ts == EXPECTED


def test_as_utc() -> None:
    assert as_utc(None) is None
    assert as_utc(datetime(2025, 12, 14, 9)) == EXPECTED
    assert as_utc(datetime(2025, 12, 14, 18, tzinfo=timezone(timedelta(hours=9)))) == EXPECTED
