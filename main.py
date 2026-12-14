"""Phone battery at 3%: one deadpan line.

Workshop notes (scored against the judge brief: on-premise single
sentence, real laugh, one specific recognisable moment, battery in
character, tight wording):

- Charger-as-emotional-support was quotable but abstract.
- Raccoon-washing-grapes was vivid but less universal.
- Flashlight-to-find-the-charger won: a concrete witnessed moment
  almost everyone has lived, with the verdict landing in the last
  word instead of a generic low-battery complaint.
"""

import os

LINE = (
    "I'm at 3% because you used me as a flashlight to find "
    "the charger, then sat back down beside it, unplugged."
)


def main() -> None:
    words = LINE.split()
    assert 1 <= len(words) <= 25, f"word count {len(words)} exceeds 25"
    assert 1 <= len(LINE) <= 200, f"char count {len(LINE)} outside gate"
    assert LINE.strip(), "line must not be blank"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{LINE} ({len(words)} words, {len(LINE)} chars)")


if __name__ == "__main__":
    main()
