from dataclasses import dataclass, field
from typing import List, Optional, Tuple
from solver.models import Section, TimeSlot, parse_time


@dataclass
class Constraints:
    blocked: Tuple[TimeSlot, ...] = field(default_factory=tuple)
    max_daily_minutes: Optional[int] = None
    keep_lunch_free: bool = False
    lunch_start: int = 13 * 60
    lunch_end: int = 14 * 60


def parse_blocked_spec(spec: str) -> TimeSlot:
    # Format: "Fri 14:00-17:00"
    parts = spec.strip().split()
    if len(parts) != 2 or "-" not in parts[1]:
        raise ValueError(f"Expected 'Day HH:MM-HH:MM', got '{spec}'")
    day = parts[0][:3].title()
    s_txt, e_txt = parts[1].split("-", 1)
    return TimeSlot(day=day, start_min=parse_time(s_txt), end_min=parse_time(e_txt), room="BLOCKED")


def section_fits_blocked(sec: Section, blocked: Tuple[TimeSlot, ...]) -> bool:
    for slot in sec.slots:
        for blk in blocked:
            if slot.overlaps(blk):
                return False
    return True


def respects_daily_limit(chosen: List[Section], candidate: Section, max_daily_minutes: Optional[int]) -> bool:
    if max_daily_minutes is None:
        return True
    totals = {}
    for sec in (*chosen, candidate):
        for sl in sec.slots:
            totals[sl.day] = totals.get(sl.day, 0) + sl.duration_min
            if totals[sl.day] > max_daily_minutes:
                return False
    return True


def respects_lunch(sec: Section, cfg: Constraints) -> bool:
    if not cfg.keep_lunch_free:
        return True
    for sl in sec.slots:
        if sl.start_min <= cfg.lunch_end and sl.end_min >= cfg.lunch_start:
            return False
    return True


def check_candidate(chosen: List[Section], candidate: Section, cfg: Optional[Constraints]) -> bool:
    if cfg is None:
        return True
    if not section_fits_blocked(candidate, cfg.blocked):
        return False
    if not respects_lunch(candidate, cfg):
        return False
    if not respects_daily_limit(chosen, candidate, cfg.max_daily_minutes):
        return False
    return True
