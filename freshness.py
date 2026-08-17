from datetime import datetime, timezone, timedelta
from dateutil import parser

def is_fresh_24h(date_value, now=None):
    now=now or datetime.now(timezone.utc)
    try:
        dt=parser.parse(date_value)
        if dt.tzinfo is None: dt=dt.replace(tzinfo=timezone.utc)
        return now-timedelta(hours=24) <= dt <= now
    except Exception:
        return False

def idempotency_key(source, url, published_at):
    return f"{source}|{url}|{published_at}"
