#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Draft candidates for the embedded excuse:
- "Sorry, my alarm and I both hit snooze on each other."
- "Sorry, my train identified as a suggestion today."
- "Sorry, I left on time, but my elevator stopped at every floor
  to collect people like it was completing a side quest."
- "Sorry, my cat sat on my keys and negotiated a later departure."

Revision reasoning (v1 -> v2): v1 ran 510 characters -- over the
500-character gate -- listed features in a flat run-on, repeated
"excuse," and closed with a generic "download today" line. V2 keeps
the elevator excuse (the most visual, specific candidate), renames
the app to the more memorable "Snoozed & Excused," opens with the
core benefit and a concrete time ("in ten seconds"), compresses
the features into one scannable sentence (lateness, commute, boss's
humour level, believable-to-absurd slider, tap-to-copy, no-repeat
memory), and ends on a fresh, quotable invitation instead of filler.
"""

import os
from pathlib import Path

ENTRY = (
    "Snoozed & Excused turns a late-for-work panic into a send-ready "
    "excuse in ten seconds. Pick your lateness, commute, and boss's "
    "humour level; slide from believable to gloriously absurd, tap to "
    "copy, and let it remember each line so you never repeat one. "
    "Today's favourite: \"Sorry, I left on time, but my elevator "
    "stopped at every floor to collect people like it was completing "
    "a side quest.\" Download Snoozed & Excused — arrive late, "
    "land charming."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
