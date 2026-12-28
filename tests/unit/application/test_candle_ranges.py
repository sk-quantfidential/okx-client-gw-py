"""Candle ranges against a server that pages the way OKX does."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Any

import pytest

from okx_client_gw.application.services.market_service import MarketDataService
from okx_client_gw.application.services.public_data_service import PublicDataService
from okx_client_gw.domain.enums import Bar

HOUR = timedelta(hours=1)
NOW = datetime.now(UTC).replace(minute=0, second=0, microsecond=0)


class OkxPaging:
    """`after` returns records earlier than it and `before` newer ones; /candles has only the latest 1440."""

    def __init__(self) -> None:
        self.endpoints: list[str] = []
        self.params: list[dict[str, str]] = []

    async def get_data(self, endpoint: str, params: dict[str, str]) -> list[Any]:
        self.endpoints.append(endpoint)
        self.params.append(params)
        history = endpoint.endswith("history-candles")
        stamps = [int((NOW - i * HOUR).timestamp() * 1000) for i in range(5000 if history else 1440)]
        rows = [
            s
            for s in stamps
            if ("after" not in params or s < int(params["after"]))
            and ("before" not in params or s > int(params["before"]))
        ]
        return [[str(s), "1", "1", "1", "1", "1", "1", "1", "1"] for s in rows[: int(params["limit"])]]


@pytest.mark.parametrize(
    ("hours", "endpoint", "calls"),
    [(10, "/api/v5/market/candles", 1), (700, "/api/v5/market/candles", 3), (2000, "/api/v5/market/history-candles", 21)],
)
async def test_every_candle_in_the_range_once(hours: int, endpoint: str, calls: int) -> None:
    server = OkxPaging()
    start = NOW - hours * HOUR
    candles = await MarketDataService(server).get_candles("BTC-USDT", Bar.H1, start_date=start, end_date=NOW)  # type: ignore[arg-type]
    assert [c.timestamp for c in candles] == [start + i * HOUR for i in range(hours)]
    assert set(server.endpoints) == {endpoint}
    assert len(server.endpoints) <= calls


async def test_funding_history_uses_the_same_range() -> None:
    class Empty(OkxPaging):
        async def get_data(self, endpoint: str, params: dict[str, str]) -> list[Any]:
            self.params.append(params)
            return []

    server = Empty()
    await PublicDataService(server).get_funding_rate_history(  # type: ignore[arg-type]
        "BTC-USDT-SWAP", start_date=NOW - HOUR, end_date=NOW
    )
    [params] = server.params
    assert int(params["before"]) < int((NOW - HOUR).timestamp() * 1000) < int(params["after"])
