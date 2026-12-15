from datetime import datetime, timezone

import pytest

from stark_fares import daily_total_cents, receipt_line, ride_fare_cents


def test_ride_fare():
    assert ride_fare_cents(10) == 275


def test_negative_minutes_rejected():
    with pytest.raises(ValueError):
        ride_fare_cents(-1)


def test_daily_cap():
    assert daily_total_cents([5, 10]) == 475
    assert daily_total_cents([10, 20, 30]) == 600


def test_receipt_line():
    when = datetime(2026, 12, 15, 14, 30, tzinfo=timezone.utc)
    assert receipt_line(10, when) == "2026-12-15 14:30 UTC  10 min  $2.75"


def test_receipt_line_defaults_to_now():
    assert receipt_line(0).endswith("UTC  0 min  $1.25")
