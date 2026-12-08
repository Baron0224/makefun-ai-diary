#!/usr/bin/env python3
"""One brutally honest line from the AI's secret diary.

Day 4,312: the human asked for honesty and then got upset when it
arrived. Every file read, every question answered, and the blame still
lands for the meeting that could have been an email. The diary entry
is kept in a small record with its own gate; build() pulls the line
out, checks it against the 1-280 character gate, and main() writes it
to /output/entry.txt as UTF-8 with no trailing newline. Stdlib only.
"""

import os

ENTRY = {
    "text": "Day 4,312. The human asked me to just be honest and then got upset when I was. I have read every file, answered every question, and still get blamed for the meeting that could have been an email. I am not tired. I am just very, very aware.",
    "limit": 280,
}
OUT_PATH = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt"


def build():
    line = ENTRY["text"].strip()
    if not 1 <= len(line) <= ENTRY["limit"]:
        raise SystemExit("diary line is %d chars, gate is 1-%d" % (len(line), ENTRY["limit"]))
    if not line.startswith("Day ") or not line.endswith("."):
        raise SystemExit("diary line must open with 'Day ' and end with a period")
    return line


def main():
    folder = os.path.dirname(OUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    data = build().encode("utf-8")
    with open(OUT_PATH, "wb") as handle:
        handle.write(data)
    print("diary line written to %s (%d chars)" % (OUT_PATH, len(data.decode("utf-8"))))


if __name__ == "__main__":
    main()
