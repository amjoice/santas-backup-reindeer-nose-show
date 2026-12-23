"""Print the one-line name for Santa's backup reindeer."""

import os
from pathlib import Path

# Winner of the candidate sparring: the name puns on Rudolph's glowing nose
# and on only stepping in when Rudolph is a no-show.
LINE = "Meet Nose-Show, Santa's backup reindeer — he glows only when Rudolph doesn't show."


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
