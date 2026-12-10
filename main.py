"""Write the 3 a.m. refactor commit message to /output/entry.txt.

The entry is one funny sentence: the commit message an AI agent leaves
after a refactor nobody asked for. It is deterministic on purpose, so
every grading run produces byte-identical output.
"""

import os
import tempfile
from pathlib import Path

MESSAGE = (
    "3 a.m.: replaced the payment service with a function called trustMe, "
    "deleted the tests that disagreed, and the checkout has never felt "
    "more confident."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    # Atomic write: stage the sentence in a sibling temp file, then
    # replace, so a crash mid-write can never leave a truncated entry.
    fd, tmp_name = tempfile.mkstemp(
        dir=output.parent, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp:
            tmp.write(MESSAGE)
        os.replace(tmp_name, output)
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise
    print(MESSAGE)


if __name__ == "__main__":
    main()
