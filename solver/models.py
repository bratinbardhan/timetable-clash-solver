from dataclasses import dataclass
from typing import Tuple

DAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat")
DAY_INDEX = {d: i for i, d in enumerate(DAYS)}


def parse_time(hhmm: str) -> int:
    parts = hhmm.strip().split(":")
    if len(parts) != 2:
        raise ValueError(f"Expected HH:MM time, got '{hhmm}'")
    h, m = int(parts[0]), int(parts[1])
    if not (0 <= h <= 23 and 0 <= m <= 59):
        raise ValueError(f"Time out of range: '{hhmm}'")
    return h * 60 + m


def fmt_time(minutes: int) -> str:
    h, m = divmod(minutes, 60)
    return f"{h:02d}:{m:02d}" 


@dataclass(frozen=True)
class TimeSlot:
    day: str
    start_min: int
    end_min: int
    room: str = ""

    def __post_init__(self):
        if self.day not in DAY_INDEX:
            raise ValueError(f"Unsupported day '{self.day}'")
        if self.start_min >= self.end_min:
            raise ValueError(f"Invalid slot range: {self.start_min}..{self.end_min}")

    def overlaps(self, other: "TimeSlot") -> bool:
        if self.day != other.day:
            return False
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


@dataclass
class Course:
    code: str
    title: str
    credits: float
    sections: Tuple[Section, ...]

    def get_section(self, sec_id: str):
        for s in self.sections:
            if s.section_id == sec_id:
                return s
        return None
