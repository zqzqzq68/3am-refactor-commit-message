"""Write the 3 a.m. refactor commit message to /output/entry.txt.

The entry is one funny sentence: the commit message an AI agent leaves
after a refactor nobody asked for. It is deterministic on purpose, so
every grading run produces byte-identical output.
"""

from pathlib import Path

MESSAGE = (
    "3 a.m.: replaced the payment service with a function called trustMe, "
    "deleted the tests that disagreed, and the checkout has never felt "
    "more confident."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(MESSAGE, encoding="utf-8")
    print(MESSAGE)


if __name__ == "__main__":
    main()
