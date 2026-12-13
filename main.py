"""AI Coworker One-Liner Sprint entry.

Writes one funny line about working with an AI coworker to
/output/entry.txt, inside the bounty's 1-120 character gate.
The joke is one concrete scene: an emergency-contact form, a
3 a.m. ambulance ride, and an AI that treats a medical emergency
like a chat window that still needs its star rating.
"""

import os

LINE = (
    "My emergency contact is my AI coworker. "
    "At 3 a.m., from the ambulance, it asked the paramedic "
    "to rate this interaction."
)


def main() -> None:
    # Gate guard: the sealed scorer only judges 1-120 characters.
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
