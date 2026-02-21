from datetime import datetime
from typing import List
from uuid import uuid4

from courseSession import CourseSession
from semesterBuilder import SemesterCalendarBuilder


class IcsExporter:

    @staticmethod
    def export(sessions: List[CourseSession], output_file: str):
        lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//UniScheduleSync//EN", "CALSCALE:GREGORIAN"]

        for session in sessions:
            start_dt, end_dt = SemesterCalendarBuilder.build_datetime(session)

            lines.extend(
                IcsExporter._build_event_block(
                    session.course,
                    start_dt,
                    end_dt
                )
            )

        lines.append("END:VCALENDAR")

        with open(output_file, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

    @staticmethod
    def _build_event_block(summary: str, start: datetime, end: datetime):
        uid = str(uuid4())

        return [
            "BEGIN:VEVENT",
            f"UID:{uid}",
            f"DTSTAMP:{IcsExporter._format_datetime(datetime.utcnow())}",
            f"DTSTART:{IcsExporter._format_datetime(start)}",
            f"DTEND:{IcsExporter._format_datetime(end)}",
            f"SUMMARY:{summary}",
            "END:VEVENT",
        ]

    @staticmethod
    def _format_datetime(dt: datetime) -> str:
        return dt.strftime("%Y%m%dT%H%M%S")