from datetime import datetime, timezone

BASE_FARE_CENTS = 125
PER_MINUTE_CENTS = 15
DAILY_CAP_CENTS = 600


def ride_fare_cents(minutes):
    if minutes < 0:
        raise ValueError("minutes cannot be negative")
    return BASE_FARE_CENTS + PER_MINUTE_CENTS * minutes


def daily_total_cents(ride_minutes):
    return min(sum(ride_fare_cents(m) for m in ride_minutes), DAILY_CAP_CENTS)


def receipt_line(minutes, when=None):
    when = when or datetime.now(timezone.utc)
    dollars = ride_fare_cents(minutes) / 100
    return f"{when:%Y-%m-%d %H:%M} UTC  {minutes} min  ${dollars:.2f}"
