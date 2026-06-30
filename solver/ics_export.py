from datetime import date, timedelta
from typing import Tuple
from solver.models import DAY_INDEX, Section


def _fmt_dt(d: date, minutes: int) -> str:
    h, m = divmod(minutes, 60)
    return f"{d.strftime('%Y%m%d')}T{h:02d}{m:02d}00"


def export_ics(schedule: Tuple[Section, ...], week_start: date, weeks: int = 16) -> str:
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//timetable-clash-solver//EN",
    ]
    uid = 1
    for sec in schedule:
        for sl in sec.slots:
            event_day = week_start + timedelta(days=DAY_INDEX[sl.day])
            lines.extend([
                "BEGIN:VEVENT",
                f"UID:tt-{uid}@local",
                f"SUMMARY:{sec.course_code} ({sec.section_id})",
                f"LOCATION:{sl.room or 'TBA'}",
                f"DTSTART:{_fmt_dt(event_day, sl.start_min)}",
                f"DTEND:{_fmt_dt(event_day, sl.end_min)}",
                f"RRULE:FREQ=WEEKLY;COUNT={max(1, weeks)}",
                "END:VEVENT",
            ])
            uid += 1
    lines.append("END:VCALENDAR")
    return "\r\n".join(lines) + "\r\n"
