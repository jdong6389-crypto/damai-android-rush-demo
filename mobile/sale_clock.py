"""Beijing wall-clock scheduling shared by the local console and the runner."""

from datetime import datetime, timedelta, timezone
import time


BEIJING = timezone(timedelta(hours=8))


def sale_time(value: str) -> datetime:
    parsed = datetime.fromisoformat(value)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=BEIJING)
    return parsed.astimezone(BEIJING)


def validate_schedule(value, formal: bool) -> None:
    """Reject stale schedules at launch, before connecting to a device."""
    if not value:
        if formal:
            raise ValueError("正式任务必须填写未来的开售时间（北京时间）")
        return
    if sale_time(value) <= datetime.now(BEIJING):
        raise ValueError("开售时间已过，请重新填写北京时间。立即演练请清空时间。")


def wait_until(target: datetime) -> None:
    """Re-read the wall clock after a sleep or an OS clock correction."""
    while True:
        remaining = (target - datetime.now(BEIJING)).total_seconds()
        if remaining <= 0:
            return
        time.sleep(min(remaining, 0.5))


def log_dispatch(logger, target, sent_at: float) -> None:
    """Log after dispatch so formatting and disk I/O do not delay the tap."""
    sent = datetime.fromtimestamp(sent_at, BEIJING)
    if target is None:
        logger.info("立即执行，电脑派发首击命令 %s", sent.isoformat(timespec="milliseconds"))
        return
    logger.info(
        "首击目标 %s，电脑派发 %s，偏差 %+.1f ms（不含手机响应）",
        target.isoformat(timespec="milliseconds"),
        sent.isoformat(timespec="milliseconds"),
        (sent - target).total_seconds() * 1000,
    )
