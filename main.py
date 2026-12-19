"""Clearance Cake Brenda: one line, worst advice actually followed."""

import os
from pathlib import Path

# Candidate lines considered:
# - "Just be yourself," said my brother, so I brought my ferret to the job
#   interview and asked about nap breaks.
# - "Fake it till you make it," my cousin said, so I nodded through a Spanish
#   wedding and accidentally agreed to be godfather to twins.
# - Dad said if the engine light stays on, turn the radio up; now my car
#   harmonizes and the mechanic knows my playlist.
# - "Never read the terms," said my roommate, so I clicked agree and now I
#   legally co-own a timeshare with a man named Greg in Ohio.
# - My barber said trust the process, so I left with a mullet, a perm, and a
#   wedding in two hours.
# Winner below: concrete advice, a visible consequence, and a final proper
# name that turns a bargain into a family legend.

# Revision: quote the advice in the uncle's own voice and make the damage
# permanent by putting Brenda in every wedding photo, not just at the table.
ENTRY = (
    "'Never pay full price for a wedding cake,' my uncle said, so every "
    "wedding photo shows my sister slicing 'Happy Retirement, Brenda.'"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
