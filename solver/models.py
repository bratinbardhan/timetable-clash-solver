from dataclasses import dataclass
from typing import Tuple

DAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat")


@dataclass(frozen=True)
class TimeSlot:
    day: str
    start_min: int
    end_min: int
    room: str = ""

    def overlaps(self, other: "TimeSlot") -> bool:
        return self.start_min < other.end_min and other.start_min < self.end_min

    @property
    def duration_min(self) -> int:
        return self.end_min - self.start_min


@dataclass(frozen=True)
class Section:
    course_code: str
    section_id: str
    instructor: str
    slots: Tuple[TimeSlot, ...]
    kind: str = "lecture"

    @property
    def key(self) -> str:
        return f"{self.course_code}:{self.section_id}"
