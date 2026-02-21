from dataclasses import dataclass
from datetime import time


@dataclass
class CourseSession:
    course: str
    weekday: int
    week_index: int
    start_time: time
    end_time: time