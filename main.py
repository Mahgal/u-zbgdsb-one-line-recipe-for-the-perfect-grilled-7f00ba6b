"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

Gate, from the official kit: /output/entry.txt, UTF-8, 1 to
200 characters, one sentence. The judge weighs a complete
recipe a stranger could cook from the sentence alone:
bread, cheese or blend, fat on the outside, heat and
timing, and one memorable trick.

How the line was built:
- The fat is the trick, so it comes first: mayonnaise
  spread thin on the outside of the sourdough. It fries
  lacy and even where butter pools and scorches, and it
  is the step people repeat after trying it once.
- The cheese is a blend with jobs: sharp cheddar for
  flavour, American for the melt that never breaks.
- Heat and timing are exact: low, three minutes a side,
  slow enough for the centre to melt before the crust
  darkens, one press so the layers fuse.
- The rest is timed too: one minute, so the cheese sets
  to a pull instead of running out at the first bite.

The program writes the line deterministically; --selftest
audits the gate length and every beat the judge weighs.
"""

import os
import sys

TEXT = (
    "Spread mayo thin on sourdough's outside, fill with "
    "sharp cheddar plus American, griddle on low 3 minutes "
    "a side, press once, rest 1 minute; the mayo crust "
    "fries lacy, never greasy."
)

LIMIT = 200


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def audit(text):
    problems = []
    if not (1 <= len(text) <= LIMIT):
        problems.append(f"length {len(text)} outside 1..{LIMIT}")
    if "\n" in text or text != text.strip() or "  " in text:
        problems.append("must be one clean line")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("must be a single sentence")
    beats = {
        "the bread": "sourdough" in text,
        "the cheese blend": "sharp cheddar plus American" in text,
        "the fat outside": "mayo thin" in text and "outside" in text,
        "the heat and timing": "low 3 minutes a side" in text,
        "the trick": "mayo crust fries lacy" in text,
    }
    for name, present in beats.items():
        if not present:
            problems.append(f"missing beat: {name}")
    return problems


def main(argv):
    if "--selftest" in argv:
        problems = audit(TEXT)
        assert not problems, problems
        print(f"selftest ok ({len(TEXT)}/{LIMIT} chars)")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
