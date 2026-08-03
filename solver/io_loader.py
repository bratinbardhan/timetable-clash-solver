import csv
import json
from collections import defaultdict
from typing import List
from solver.models import Course, Section, TimeSlot, parse_time


def load_json_catalog(path: str) -> List[Course]:
    with open(path, encoding="utf-8") as f:
        raw = json.load(f)

    courses: List[Course] = []
    for item in raw.get("courses", []):
        code = item["code"].strip().upper()
        title = item.get("title", code).strip()
        credits = float(item.get("credits", 3.0))
        secs = []
        for s in item.get("sections", []):
            slots = tuple(
                TimeSlot(
                    day=sl["day"].strip()[:3].title(),
                    start_min=parse_time(sl["start"]),
                    end_min=parse_time(sl["end"]),
                    room=sl.get("room", "").strip(),
                )
                for sl in s.get("slots", [])
            )
            secs.append(
                Section(
                    course_code=code,
                    section_id=str(s["id"]).strip(),
                    instructor=s.get("instructor", "TBA").strip(),
                    slots=slots,
                    kind=s.get("kind", "lecture").strip().lower(),
                )
            )
        courses.append(Course(code=code, title=title, credits=credits, sections=tuple(secs)))
    return courses


def load_csv_catalog(path: str) -> List[Course]:
    course_meta = {}
    sec_slots = defaultdict(list)
    sec_meta = {}

    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if not row or not (row.get("course_code") or "").strip():
                continue
            code = row["course_code"].strip().upper()
            sec_id = row["section_id"].strip()
            course_meta[code] = (
                row.get("title", code).strip(),
                float(row.get("credits", 3.0)),
            )
            sec_meta[(code, sec_id)] = (
                row.get("instructor", "TBA").strip(),
                row.get("kind", "lecture").strip().lower(),
            )
            slot = TimeSlot(
                day=row["day"].strip()[:3].title(),
                start_min=parse_time(row["start"]),
                end_min=parse_time(row["end"]),
                room=row.get("room", "").strip(),
            )
            if slot not in sec_slots[(code, sec_id)]:
                sec_slots[(code, sec_id)].append(slot)

    courses: List[Course] = []
    for code, (title, credits) in course_meta.items():
        secs = []
        for (c, sid), slots in sec_slots.items():
            if c == code:
                inst, kind = sec_meta[(c, sid)]
                secs.append(Section(code, sid, inst, tuple(slots), kind))
        courses.append(Course(code, title, credits, tuple(secs)))
    return courses


def load_catalog(path: str) -> List[Course]:
    if path.lower().endswith(".csv"):
        return load_csv_catalog(path)
    return load_json_catalog(path)
