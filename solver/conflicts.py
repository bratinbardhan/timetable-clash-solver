from typing import Dict, List, Set, Tuple
from solver.models import Course, Section


def sections_conflict(a: Section, b: Section) -> bool:
    for sa in a.slots:
        for sb in b.slots:
            if sa.overlaps(sb):
                return True
    return False


def build_section_conflict_map(courses: List[Course]) -> Dict[str, Set[str]]:
    all_secs = [s for c in courses for s in c.sections]
    adj: Dict[str, Set[str]] = {s.key: set() for s in all_secs}
    for i in range(len(all_secs)):
        for j in range(i + 1, len(all_secs)):
            a, b = all_secs[i], all_secs[j]
            if a.course_code == b.course_code:
                continue
            if sections_conflict(a, b):
                adj[a.key].add(b.key)
                adj[b.key].add(a.key)
    return adj
