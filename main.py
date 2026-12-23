"""Entry for make.fun: Your Fridge Writes Your Dating Profile.

Candidates considered (judged on punchline, specific fridge contents,
and fridge voice):
  1. "Single, emotionally available, and the proud owner of three
     mustards, no food, and a Tupperware from March we're both afraid
     to open."  -- specific, but the fridge voice is weak.
  2. "I've seen him at 2 a.m. in his underwear eating shredded cheese
     by the handful, and somehow he's still the catch here."
     -- vivid witness voice, but the contents are thin.
  3. "He's kept the same wilting spinach for two weeks out of
     optimism -- imagine how loyal he'll be to you, especially if
     you also slowly go bad."  -- good twist, slower punchline.
  4. The mystery-Tupperware commitment line below -- dating-profile
     framing, a specific container, escalating proof of commitment,
     and the mother's health inspection as the closing punchline.
"""

import os

LINE = (
    "Swipe right — I'm his fridge, and he commits: the mystery "
    "Tupperware in me has survived three apartments, two breakups, "
    "and his mother's health inspection."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
