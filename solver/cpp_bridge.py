import os
import subprocess
from typing import List
from solver.models import DAY_INDEX, Course


def serialize_for_cpp(courses: List[Course], max_results: int = 200) -> str:
    lines = [f"{len(courses)} {max_results}"]
    for c in courses:
        lines.append(str(len(c.sections)))
        for s in c.sections:
            parts = [s.key, str(len(s.slots))]
            for sl in s.slots:
                parts.extend([str(DAY_INDEX[sl.day]), str(sl.start_min), str(sl.end_min)])
            lines.append(" ".join(parts))
    return "\n".join(lines) + "\n"


def run_cpp_solver(courses: List[Course], binary_path: str, max_results: int = 200) -> List[List[str]]:
    if not os.path.isfile(binary_path):
        raise FileNotFoundError(f"C++ solver binary not found at {binary_path}")
    payload = serialize_for_cpp(courses, max_results=max_results)
    res = subprocess.run([binary_path], input=payload, text=True, capture_output=True, check=True)
    out = []
    for line in res.stdout.splitlines():
        if not line or line.startswith("COUNT "):
            continue
        out.append(line.split())
    return out
