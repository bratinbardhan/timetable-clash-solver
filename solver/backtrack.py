from typing import List, Tuple
from solver.conflicts import build_section_conflict_map
from solver.models import Course, Section


def solve_timetables(courses: List[Course], max_results: int = 200) -> List[Tuple[Section, ...]]:
    conflict_map = build_section_conflict_map(courses)
    ordered = sorted(courses, key=lambda c: (len(c.sections), -sum(len(conflict_map[s.key]) for s in c.sections), c.code))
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
            clashes = conflict_map[sec.key]
            if any(prev.key in clashes for prev in chosen):
                continue
            chosen.append(sec)
            dfs(idx + 1)
            chosen.pop()

    dfs(0)
    return solutions
