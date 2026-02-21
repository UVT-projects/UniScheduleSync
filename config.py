from datetime import date

# Reference Monday for each week (S1-S14)
# Note the gap for Easter between S6 and S7
WEEK_MONDAYS = [
    date(2026, 2, 23),  # S1
    date(2026, 3, 2),   # S2
    date(2026, 3, 9),   # S3
    date(2026, 3, 16),  # S4
    date(2026, 3, 23),  # S5
    date(2026, 3, 30),  # S6
    date(2026, 4, 13),  # S7 (Week starting with Easter Monday)
    date(2026, 4, 20),  # S8
    date(2026, 4, 27),  # S9
    date(2026, 5, 4),   # S10
    date(2026, 5, 11),  # S11
    date(2026, 5, 18),  # S12
    date(2026, 5, 25),  # S13
    date(2026, 6, 1),   # S14
]

WEEKDAY_MAP = {
    "LUNI": 0,
    "MARȚI": 1,
    "MARTI": 1,
    "MIERCURI": 2,
    "JOI": 3,
    "VINERI": 4,
    "SÂMBĂTĂ": 5,
    "SAMBATA": 5,
    "DUMINICĂ": 6,
    "DUMINICA": 6,
}

# X-coordinates for S1-S14 columns in the PDF
# Used to align time slots with the correct week
COLUMN_X_COORDS = [
    217.19, 258.53, 300.83, 343.13, 384.46, 425.80, 467.14,
    508.48, 549.82, 589.23, 631.05, 671.91, 713.25, 754.58
]
