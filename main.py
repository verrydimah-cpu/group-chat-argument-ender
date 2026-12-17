"""The One Reply That Ends Any Group-Chat Argument.

Mechanic: a deadpan, mock-official referee ruling that gives everyone
a win, denies anyone the last word, and quietly makes typing next the
losing move -- whoever breaks the silence volunteers for the thankless
planning work and the parking bill. The argument ends not because it
is resolved, but because continuing it suddenly costs more than
dropping it, so the whole chat chooses silence and pretends it won.
"""

import os
from pathlib import Path

LINE = (
    "Referee's ruling: everyone wins, nobody gets the last word—and "
    "whoever types next volunteers to plan the whole holiday "
    "and pay for parking."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
