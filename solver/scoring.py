from collections import defaultdict
from dataclasses import dataclass
from typing import Dict, List, Tuple
from solver.models import Section, TimeSlot


@dataclass(frozen=True)
class ScoreWeights:
    idle_gap_penalty_per_hr: float = 2.0
    early_class_penalty: float = 3.0
    early_cutoff_min: int = 9 * 60 + 30
    free_day_bonus: float = 5.0
    marathon_penalty: float = 4.0


def group_slots_by_day(schedule: Tuple[Section, ...]) -> Dict[str, List[TimeSlot]]:
    by_day: Dict[str, List[TimeSlot]] = defaultdict(list)
    for sec in schedule:
        for sl in sec.slots:
            by_day[sl.day].append(sl)
    for day in by_day:
        by_day[day].sort(key=lambda s: s.start_min)
    return by_day


def score_schedule(schedule: Tuple[Section, ...], weights: ScoreWeights = ScoreWeights()) -> float:
    by_day = group_slots_by_day(schedule)
    score = 100.0

    free_weekdays = 5 - sum(1 for d in ("Mon", "Tue", "Wed", "Thu", "Fri") if d in by_day)
    score += free_weekdays * weights.free_day_bonus

    for slots in by_day.values():
        if slots[0].start_min < weights.early_cutoff_min:
            score -= weights.early_class_penalty
        streak = slots[0].duration_min
        for prev, nxt in zip(slots, slots[1:]):
            gap_min = max(0, nxt.start_min - prev.end_min)
            if gap_min <= 15:
                streak += nxt.duration_min
                if streak >= 240:
                    score -= weights.marathon_penalty
            else:
                streak = nxt.duration_min
            if gap_min > 30:
                score -= (gap_min / 60.0) * weights.idle_gap_penalty_per_hr

    return round(score, 2)


PROFILES: Dict[str, ScoreWeights] = {
    "balanced": ScoreWeights(),
    "compact": ScoreWeights(idle_gap_penalty_per_hr=4.5, early_class_penalty=1.0, free_day_bonus=6.0),
    "late": ScoreWeights(idle_gap_penalty_per_hr=1.5, early_class_penalty=7.0, early_cutoff_min=10 * 60, free_day_bonus=3.0),
}


def explain_score(schedule: Tuple[Section, ...], weights: ScoreWeights = ScoreWeights()) -> Dict[str, float]:
    by_day = group_slots_by_day(schedule)
    total_gap_min = 0
    early_days = 0
    for slots in by_day.values():
        if slots[0].start_min < weights.early_cutoff_min:
            early_days += 1
        for prev, nxt in zip(slots, slots[1:]):
            gap = max(0, nxt.start_min - prev.end_min)
            if gap > 30:
                total_gap_min += gap
    return {
        "score": score_schedule(schedule, weights),
        "active_days": len(by_day),
        "early_days": early_days,
        "idle_gap_hours": round(total_gap_min / 60.0, 2),
    }
