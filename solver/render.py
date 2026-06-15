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
            loc = room or "TBA"
            lines.append(f"  {fmt_time(st)}-{fmt_time(en)}  {code:<8s} sec {sid:<3s}  [{loc}]")
    return "\n".join(lines)


def render_markdown(schedule: Tuple[Section, ...]) -> str:
    rows = []
    for sec in schedule:
        for sl in sec.slots:
            rows.append((DAYS.index(sl.day), sl.start_min, sl.day, fmt_time(sl.start_min), fmt_time(sl.end_min), sec.course_code, sec.section_id, sl.room or "-"))
    rows.sort()
    out = [
        "| Day | Time | Course | Section | Room |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for _, _, day, st, en, code, sid, room in rows:
        out.append(f"| {day} | {st}-{en} | {code} | {sid} | {room} |")
    return "\n".join(out)
