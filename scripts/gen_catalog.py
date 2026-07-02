import json
import random
import sys

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]
START_HOURS = [9, 10, 11, 12, 14, 15, 16]


def make_catalog(num_courses=9, sections_per_course=4, seed=42):
    rng = random.Random(seed)
    courses = []
    for i in range(1, num_courses + 1):
        secs = []
        for s in range(sections_per_course):
            days = rng.sample(DAYS, k=2)
            slots = []
            for d in days:
                h = rng.choice(START_HOURS)
                slots.append({"day": d, "start": f"{h:02d}:00", "end": f"{h + 1:02d}:00", "room": f"R-{100 + i}"})
            secs.append({"id": chr(65 + s), "instructor": f"Prof. {i}{s}", "slots": slots})
        courses.append({"code": f"CS{400 + i}", "title": f"Course {i}", "credits": 3, "sections": secs})
    return {"semester": "Synthetic Bench", "courses": courses}


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    out = sys.argv[2] if len(sys.argv) > 2 else "synthetic_catalog.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump(make_catalog(num_courses=n), f, indent=2)
    print(f"Wrote {out} ({n} courses)")
