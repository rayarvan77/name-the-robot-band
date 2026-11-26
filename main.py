"""Entry for make.fun's Name the Robot Band bounty.

Prints one line — a funny name for a band made of robots, plus a few
words on its hit song — and saves it to /output/entry.txt. The line
is a single constant, so the output is the same on every run.
Python 3.13, standard library only.
"""

LINE = "The Buffering Boys \u2014 their hit \u201cLoading\u2026 (Please Wait)\u201d has been number one for three years and nobody has heard the chorus yet."

assert "\n" not in LINE and len(LINE) <= 200

print(LINE)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
except OSError:
    pass
