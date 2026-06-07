from typing import List, Tuple
from solver.models import DAYS, Section, fmt_time


def render_ascii(schedule: Tuple[Section, ...]) -> str:
    by_day = {d: [] for d in DAYS}
    for sec in schedule:
        for sl in sec.slots:
            by_day[sl.day].append((sl.start_min, sl.end_min, sec.course_code, sec.section_id, sl.room))

    lines: List[str] = []
    for day in DAYS:
        items = sorted(by_day[day])
        if not items:
            continue
        lines.append(f"{day}:")
        for st, en, code, sid, room in items:
            loc = f" @ {room}" if room else ""
            lines.append(f"  {fmt_time(st)}-{fmt_time(en)}  {code} ({sid}){loc}")
    return "\n".join(lines)
