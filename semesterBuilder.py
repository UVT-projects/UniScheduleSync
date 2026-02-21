from datetime import datetime, timedelta

from config import WEEK_MONDAYS
from courseSession import CourseSession


class SemesterCalendarBuilder:

    @staticmethod
    def build_datetime(session: CourseSession) -> (datetime, datetime):
        # Get the Monday for that specific week index
        week_monday = WEEK_MONDAYS[session.week_index]
        
        # Add the day offset
        event_date = week_monday + timedelta(days=session.weekday)

        start_dt = datetime.combine(event_date, session.start_time)
        end_dt = datetime.combine(event_date, session.end_time)

        return start_dt, end_dt
