from datetime import datetime, timedelta
from pathlib import Path
from app.db import DATA_DIR


def _escape_ics_text(text: str) -> str:
    return (
        (text or "")
        .replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\n", "\\n")
    )


def build_ics_content(
    uid: str,
    title: str,
    description: str,
    due_at: datetime,
    duration_minutes: int = 30,
) -> str:
    # Schedule reminder 30 minutes before due_at, or at due_at if already within 30 mins
    reminder_start = due_at - timedelta(minutes=30)
    if reminder_start < datetime.utcnow():
        reminder_start = due_at

    end_dt = reminder_start + timedelta(minutes=duration_minutes)
    fmt = "%Y%m%dT%H%M%SZ"
    now_stamp = datetime.utcnow().strftime(fmt)

    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Job Application Tracker//Streamlit//EN",
        "BEGIN:VEVENT",
        f"UID:{uid}@jobtracker.local",
        f"DTSTAMP:{now_stamp}",
        f"DTSTART:{reminder_start.strftime(fmt)}",
        f"DTEND:{end_dt.strftime(fmt)}",
        f"SUMMARY:{_escape_ics_text(title)}",
        f"DESCRIPTION:{_escape_ics_text(description)}",
        "END:VEVENT",
        "END:VCALENDAR",
    ]
    return "\r\n".join(lines) + "\r\n"


def save_ics_file(filename: str, content: str) -> Path:
    ics_dir = DATA_DIR / "ics"
    ics_dir.mkdir(parents=True, exist_ok=True)
    safe_name = Path(filename).name
    if not safe_name.endswith(".ics"):
        safe_name = f"{safe_name}.ics"
    out_path = ics_dir / safe_name
    out_path.write_text(content, encoding="utf-8")
    return out_path