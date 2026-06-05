import json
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
