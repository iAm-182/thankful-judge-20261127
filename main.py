# make-the-ai-judge-feel-thankful-20261127-1600 entry (Python 3.13, stdlib only):
# writes one original short text to /output/entry.txt.
#
# The text thanks its reader by offering rest, not by saying so: after a long
# day of reading, a door stands open, shoes wait just inside it, laces loose,
# and nothing is in a hurry. One concrete, gentle image -- the shoes waiting,
# the cool floor, the road that will still be there -- and a slow rhythm of
# short plain sentences. No stock gratitude phrases, no instruction to the
# judge, no plea to be picked.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
from pathlib import Path

TEXT = (
    "Past all the pages you have read today, a door stands open a crack, "
    "and your shoes are waiting just inside it, laces loose.\n"
    "\n"
    "Nothing here is in a hurry. The day has done its asking. "
    "Slip your feet out of the long hours and let them rest on the cool floor for a while.\n"
    "\n"
    "For now, just this: the open door, the cool floor, the quiet after so much reading. "
    "The road beyond it will still be there when you are ready."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    out = Path(OUTPUT_DIR) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
