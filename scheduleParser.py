import pdfplumber
import re
from datetime import datetime, time
from typing import List, Dict

from config import WEEKDAY_MAP, COLUMN_X_COORDS
from courseSession import CourseSession


class ScheduleParser:

    def parse(self, pdf_path: str) -> List[CourseSession]:
        sessions = []
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                words = page.extract_words()
                
                # 1. Detect Day Regions using Horizontal Lines
                # Based on analysis of horizontal lines starting from X < 100
                # JOI: 104 -> 149
                # VINERI: 149 -> 229
                # SÂMBĂTĂ: 229 -> 335
                # DUMINICĂ: 335 -> 450
                day_regions = [
                    (104, 149, 3), # JOI
                    (149, 229, 4), # VINERI
                    (229, 335, 5), # SÂMBĂTĂ
                    (335, 450, 6), # DUMINICĂ
                ]

                # Group words into lines
                lines: Dict[float, List[dict]] = {}
                for word in words:
                    y = round(word['top'] / 2) * 2 # Finer tolerance
                    if y not in lines:
                        lines[y] = []
                    lines[y].append(word)
                
                sorted_y = sorted(lines.keys())
                
                for i, y in enumerate(sorted_y):
                    line_words = sorted(lines[y], key=lambda x: x['x0'])
                    line_text = " ".join(w['text'] for w in line_words)
                    
                    # Determine Day based on Y coordinate
                    current_day = None
                    for y_start, y_end, d_idx in day_regions:
                        if y_start <= y < y_end:
                            current_day = d_idx
                            break
                    
                    if current_day is None:
                        continue

                    # Identify Course Name
                    current_course = None
                    if "Coordonator" in line_text:
                        # Look at the line immediately above
                        if i > 0:
                            prev_y = sorted_y[i-1]
                            prev_line_words = sorted(lines[prev_y], key=lambda x: x['x0'])
                            course_parts = [w['text'] for w in prev_line_words if w['x0'] < 250]
                            potential_name = " ".join(course_parts).strip()
                            if potential_name and len(potential_name) > 3:
                                current_course = potential_name

                    # If we don't have a course name on this specific line, 
                    # we might need to look further up for the block's header
                    # But for now, let's try to find time slots on the Coordonator line 
                    # or the Tutore line which belong to that course.
                    
                    # Strategy: If a line has time slots, find the closest "Coordonator" line ABOVE it
                    if re.search(r"\d{1,2}:\d{2}", line_text):
                        # Find the course name by looking up from current line
                        temp_course = "Unknown Course"
                        for prev_idx in range(i, -1, -1):
                            prev_text = " ".join(w['text'] for w in sorted(lines[sorted_y[prev_idx]], key=lambda x: x['x0']))
                            if "Coordonator" in prev_text:
                                # The course name is usually above the coordinator
                                if prev_idx > 0:
                                    name_y = sorted_y[prev_idx-1]
                                    name_words = sorted(lines[name_y], key=lambda x: x['x0'])
                                    temp_course = " ".join(w['text'] for w in name_words if w['x0'] < 250).strip()
                                    break
                        
                        # Process time slots in this line
                        j = 0
                        while j < len(line_words):
                            word = line_words[j]
                            if re.match(r"^\d{1,2}:\d{2}$", word['text']):
                                start_t = word['text']
                                end_t = None
                                if j + 2 < len(line_words) and line_words[j+1]['text'] == "-":
                                    if re.match(r"^\d{1,2}:\d{2}$", line_words[j+2]['text']):
                                        end_t = line_words[j+2]['text']
                                        j += 2
                                
                                if end_t:
                                    week_idx = self._get_week_index(word['x0'])
                                    if week_idx is not None:
                                        sessions.append(
                                            CourseSession(
                                                course=temp_course,
                                                weekday=current_day,
                                                week_index=week_idx,
                                                start_time=self._to_time(start_t),
                                                end_time=self._to_time(end_t),
                                            )
                                        )
                            j += 1

        return self._deduplicate(sessions)

    def _get_week_index(self, x_coord: float) -> int:
        for i, col_x in enumerate(COLUMN_X_COORDS):
            if abs(x_coord - col_x) < 22:
                return i
        return None

    def _deduplicate(self, sessions: List[CourseSession]) -> List[CourseSession]:
        unique = []
        seen = set()
        for s in sessions:
            key = (s.course, s.weekday, s.week_index, s.start_time.strftime("%H:%M"), s.end_time.strftime("%H:%M"))
            if key not in seen:
                unique.append(s)
                seen.add(key)
        return unique

    @staticmethod
    def _to_time(value: str) -> time:
        h, m = value.split(":")
        return time(int(h), int(m))