from typing import List, Tuple
from solver.conflicts import sections_conflict
from solver.models import Course, Section


def solve_timetables(courses: List[Course], max_results: int = 200) -> List[Tuple[Section, ...]]:
    ordered = sorted(courses, key=lambda c: (len(c.sections), c.code))
    solutions: List[Tuple[Section, ...]] = []
    chosen: List[Section] = []

    def dfs(idx: int):
        if len(solutions) >= max_results:
            return
        if idx == len(ordered):
            solutions.append(tuple(chosen))
            return
        course = ordered[idx]
        for sec in course.sections:
            if any(sections_conflict(sec, prev) for prev in chosen):
                continue
            chosen.append(sec)
            dfs(idx + 1)
            chosen.pop()

    dfs(0)
    return solutions
