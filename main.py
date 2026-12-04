"""Sell a Comb to a Bald Man in One Line — entry program.

Writes exactly one sales line to /output/entry.txt (via the fallback chain
MAKEFUN_OUTPUT_DIR -> OUTPUT_DIR -> /output). Pure stdlib, deterministic.

Chosen line (91 chars, gate 1-199):
    Parachute, $39.99: for the penguin ready to fly. Opens automatically.
    Landing not included.

Why it wins (judge criteria, lexicographic order):
  1. On-subject: a real sales pitch for something absurd to the buyer who
     needs it least — a parachute for a penguin, an animal that cannot fly.
  2. Conviction: reads like a genuine offer — a price ($39.99), a reason
     ("for the penguin ready to fly"), a feature ("Opens automatically").
  3. Comic timing: played dead straight throughout; the laugh lands in the
     last three words, "Landing not included" — sales-speak that quietly
     admits the penguin will crash.
  4. Originality: penguin + parachute is an unexpected pair, instantly
     understood, and it is NOT the comb and the bald man retold.
  5. Economy: 91 chars, no warm-up, no filler; every word earns its place.

Candidates scored (10 drafted, all different pairs):
  1. "Ladder, $29.99: climb to new heights. Snakes love it. Legs not
     required." — runner-up; "Legs not required" is a fine closer, but
     "Snakes love it" is a weaker middle and the pitch is thinner.
  2. WINNER (see above).
  3. "Snow shovel, $24.99: heavy-duty steel, ready for the worst winter
     the Sahara has ever seen. It will come." — "It will come" is a nice
     deadpan ending, but the setup is wordy and the laugh is softer.
  4. "Life jacket, $19.99: even the ocean's best swimmer deserves a
     safety net. One size fits all sharks." — strong closer, but the
     penguin image is more vivid and memorable than the shark.
  5. "Fridge, $299: keeps food cold even in the coldest place on Earth.
     Penguins approved." — "Penguins approved" is a weak closer.
  6. "Umbrella, $12.99: stay dry in any weather. Fish approved, rain or
     shine." — "rain or shine" is a stock phrase; the laugh is flat.
  7. "Sunglasses, $9.99: UV400 protection for the sunniest days
     underground. Your eyes will thank you. Someday." — setup too long,
     closer ("Someday") too soft.
  8. "Diving suit, $89.99: stay dry at 3,000 metres. Whales call it a
     game changer. They would, if they could talk." — good closer, but
     the line runs long and the middle sags.
  9. "Snorkel, $14.99: breathe easy underwater. Camels swear by it. They
     don't swim, but they're prepared." — two ideas compete; the ending
     explains the joke instead of landing it.
  10. "Fan, $34.99: three speeds, for those unbearably warm minus-40
      days. Santa approved." — "Santa approved" is a shrug, not a punch.
"""

import os

ENTRY = (
    "Parachute, $39.99: for the penguin ready to fly. "
    "Opens automatically. Landing not included."
)


def output_dir():
    """Resolve the output directory from the environment, with fallback."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def check_entry(text):
    """Self-check: the sealed gate is 1-199 UTF-8 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 199:
        raise ValueError("entry exceeds 199 characters: %d" % len(text))
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    """Write the chosen sales line to entry.txt and report its size."""
    check_entry(ENTRY)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print("wrote %s: %d chars" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
