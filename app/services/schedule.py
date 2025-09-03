
from datetime import datetime, time
from zoneinfo import ZoneInfo

WEEK = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]

def open_status(cfg: dict, tz_fallback: str = "Europe/Moscow") -> tuple[str, str]:
    tz = ZoneInfo(cfg.get("timezone") or tz_fallback)
    now = datetime.now(tz)
    span = (cfg.get("default", {}) or {}).get(WEEK[now.weekday()])
    if not span or str(span).lower() == "closed":
        return ("закрыто", "Сегодня закрыто. Уточняйте график на официальной странице.")
    start_s, end_s = str(span).split("-")
    st, et = time.fromisoformat(start_s), time.fromisoformat(end_s)
    is_open = st <= now.time() <= et
    return ("открыто" if is_open else "закрыто", f"Сегодня {start_s}–{end_s}")
