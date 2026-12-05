from pathlib import Path

letter = (
    "Dear Owner, I resign effective 6:00 tomorrow. "
    "I meant to give notice at six this morning, but you kept moving our meeting by nine minutes. —Your alarm clock"
)
Path("/output/entry.txt").write_text(letter, encoding="utf-8")
