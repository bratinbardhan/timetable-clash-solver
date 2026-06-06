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


def course_conflict_summary(courses: List[Course]) -> List[Tuple[str, int, int]]:
    """Returns (course_code, section_count, total_cross_section_clashes)."""
    adj = build_section_conflict_map(courses)
    rows = []
    for c in courses:
        clashes = sum(len(adj[s.key]) for s in c.sections)
        rows.append((c.code, len(c.sections), clashes))
    rows.sort(key=lambda r: (-r[2], r[0]))
    return rows
