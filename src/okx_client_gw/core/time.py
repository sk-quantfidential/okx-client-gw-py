"""Time helpers. OKX sends Unix milliseconds in UTC; every datetime this package returns is UTC-aware."""

from __future__ import annotations

from datetime import UTC, datetime


def as_utc(value: datetime | None) -> datetime | None:
    """Return `value` as an aware UTC datetime. A naive value is taken to be UTC already."""
    if value is None:
        return None
    if value.tzinfo is None:
        return value.replace(tzinfo=UTC)
    return value.astimezone(UTC)
