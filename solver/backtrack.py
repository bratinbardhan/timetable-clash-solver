from typing import List, Optional, Tuple
from solver.constraints import Constraints, check_candidate
from solver.scoring import PROFILES, ScoreWeights, score_schedule
from solver.conflicts import build_section_conflict_map
from solver.models import Course, Section


def solve_timetables(
    courses: List[Course],
    constraints: Optional[Constraints] = None,
    max_results: int = 200,
    profile: str = "balanced",
) -> List[Tuple[float, Tuple[Section, ...]]]:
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
            if not check_candidate(chosen, sec, constraints):
                continue
            chosen.append(sec)
            dfs(idx + 1)
            chosen.pop()

    dfs(0)
    weights: ScoreWeights = PROFILES.get(profile, PROFILES['balanced'])
    ranked = [(score_schedule(sol, weights), sol) for sol in solutions]
    ranked.sort(key=lambda item: (-item[0], tuple(s.key for s in item[1])))
    return ranked
