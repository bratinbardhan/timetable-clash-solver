from typing import List, Tuple
from solver.conflicts import sections_conflict
from solver.models import Course, Section


def solve_timetables(courses: List[Course], max_results: int = 200) -> List[Tuple[Section, ...]]:
    solutions: List[Tuple[Section, ...]] = []
    chosen: List[Section] = []

    def dfs(idx: int):
        if len(solutions) >= max_results:
            return
        if idx == len(courses):
            solutions.append(tuple(chosen))
            return
        course = courses[idx]
        for sec in course.sections:
            print("trying", sec.key)
            if any(sections_conflict(sec, prev) for prev in chosen):
                continue
            chosen.append(sec)
            dfs(idx + 1)
            chosen.pop()

    dfs(0)
    return solutions
