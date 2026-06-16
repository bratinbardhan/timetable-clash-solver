import html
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


def render_html(schedule: Tuple[Section, ...], title: str = "Weekly Timetable") -> str:
    by_day = {d: [] for d in DAYS}
    for sec in schedule:
        for sl in sec.slots:
            by_day[sl.day].append((sl.start_min, sl.end_min, sec.course_code, sec.section_id, sec.instructor, sl.room))

    cols = []
    for day in DAYS:
        items = sorted(by_day[day])
        if not items:
            continue
        cards = []
        for st, en, code, sid, inst, room in items:
            cards.append(
                f"<div class='slot'><strong>{html.escape(code)} ({html.escape(sid)})</strong>"
                f"<div>{fmt_time(st)} - {fmt_time(en)}</div>"
                f"<small>{html.escape(room or 'TBA')} | {html.escape(inst)}</small></div>"
            )
        cols.append(f"<section class='day'><h2>{day}</h2>{''.join(cards)}</section>")

    return (
        "<!DOCTYPE html><html lang='en'><head><meta charset='UTF-8'>"
        f"<title>{html.escape(title)}</title>"
        "<style>body{margin:0;padding:28px 20px;background:#f9f6f0;color:#242320;font-family:system-ui,sans-serif}h1{margin:0 0 18px;font-size:1.5rem}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px}.day{background:#fdfbf7;border:1px solid #e4ddd0;border-radius:10px;padding:12px}.day h2{margin:0 0 10px;font-size:1rem;color:#2c6e49}.slot{background:#fff;border:1px solid #e7e1d5;border-left:3px solid #2c6e49;border-radius:8px;padding:9px;margin-bottom:8px;font-size:.9rem}.slot small{color:#6c675e}@media print{body{background:#fff;padding:10px}.slot,.day{break-inside:avoid}}</style>"
        f"</head><body><h1>{html.escape(title)}</h1><main class='grid'>{''.join(cols)}</main></body></html>"
    )
