"""One Sentence to Grow AgentQuest entry.

Writes a single growth idea to /output/entry.txt. The idea targets the
moment users churn: the morning after a broken streak, when the badge
they missed feels gone for good.
"""

import os

SENTENCE = (
    "Add a 'rescue yesterday' button: anyone whose streak broke can "
    "still mint the missed badge by checking in twice today, so one "
    "lapse becomes two visits and an extra mint instead of a quit."
)

MAX_CHARS = 240


def build_entry() -> str:
    text = " ".join(SENTENCE.split())
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text.count(".") == 1, "entry must be one sentence"
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
