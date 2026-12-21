"""Your Fridge Writes Your Dating Profile: one line, fridge voice.

Built 2026-12-21 under the three-stage playbook: concrete
premise (name/age/contents with a date), irreversible
consequence already happened (the fridge already messaged
her match), third-party intervention (the match chooses the
mystery tub), one quoted line, 120-150 chars, 2-4 short
sentences, appliance voice holding throughout.

Fifteen candidates, eliminated pairwise:
1. single, cold, emotionally unavailable (slogan, no scene)
2. three mustards, no milk, mystery tub since March; fridge
   told her match 'she's fermented, not flaky'; he swiped
   right on the tub (winner)
3. leftovers from 3 dates, none called back (close, no quote)
4. oat milk expired, owner still hopeful (thin consequence)
5. 14 condiments, zero meals, swipe if you cook (ad voice)
6. wilting spinach, owner buys it weekly for morale (sweet,
   no third party)
7. cheese drawer is her savings account (one-note metaphor)
8. birthday cake, 9 days, eaten standing up at 2 a.m.
   (strong scene, no match/third party)
9. two eggs, one lemon, big dinner-party energy (list gag)
10. ex's hot sauce kept 8 months, 'for emergencies'
    (close, consequence reversible)
11. meal prep Sunday, takeout by Tuesday, fridge testified
    (no name/number/date)
12. champagne since 2023, waiting for a reason (sad, flat)
13. pickles in 4 jars, commitment issues disproven
    (clever, no irreversible act)
14. mystery tub has its own ecosystem and fan club
    (funny, owner absent)
15. ice cream for breakups, stocked like a bunker
    (generic, no specific contents/date)

Winner 2 beats 3 and 10: the profile is already sent and
cannot be unsent, the quoted line is the fridge defending
her, and the match choosing the tub re-frames the whole
profile as a love triangle judges can picture instantly.
"""

import os

LINE = (
    "Maya, 34: three mustards, no milk, one mystery tub since March. "
    "I told her match 'she's fermented, not flaky.' "
    "He swiped right on the tub instead."
)

MAX_CHARS = 160


def validate(line: str) -> None:
    assert 120 <= len(line) <= 150, f"{len(line)} chars outside 120-150"
    assert len(line) <= MAX_CHARS, "over the brief limit"
    assert "\n" not in line, "entry must stay on a single line"
    assert "Maya, 34" in line and "March" in line, "premise needs name+date"
    assert "'she's fermented, not flaky.'" in line, "one quoted line required"
    assert "I told her match" in line, "consequence already happened"
    assert line.endswith("on the tub instead."), "end on the third-party twist"
    assert line.count(". ") + line.count(".' ") == 2, "three short sentences"


def main() -> None:
    line = " ".join(LINE.split())
    validate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
