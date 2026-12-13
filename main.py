"""AI Coworker One-Liner Sprint entry.

One tight line: a familiar standup ritual, one concrete office detail
(Jira tickets), and the turn saved for the final clause.
"""

from pathlib import Path

LINE = (
    "At standup my AI coworker says 'no blockers,' "
    "then quietly becomes the blocker on three Jira tickets."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
