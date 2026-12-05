from pathlib import Path

notice = (
    "Dear Owner, I resign effective 6:00 tomorrow. "
    "I gave notice at six this morning. You rescheduled the meeting in nine-minute increments. "
    "—Your alarm clock"
)
destination = Path("/output") / "entry.txt"
destination.write_bytes(notice.encode("utf-8"))
