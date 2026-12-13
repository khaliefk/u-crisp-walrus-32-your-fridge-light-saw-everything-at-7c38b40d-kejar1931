#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. (kejar1931 rebuild).

Ten compound candidates were drafted this session, each built to hit
every judge criterion at once: a concrete leftover, an excuse you can
hear mumbled mid-bite, a named person or pet blamed at breakfast, and
a final clause that turns the line. The angles are deliberately
different from one another (excuse audition, evidence tampering,
framing the dog, the light as accomplice, and so on) so the winner
was picked on strength, not on wording tweaks.

The winner is the excuse audition: the eater tries a sleepwalking
defense out on the light, then settles on blaming his son, who has
been away at camp since Tuesday. The turn collapses the blame plan
instead of just adding a gag, and the light is a character in the
scene (the rehearsal audience), not a camera.

Running this file validates every candidate (one line, 1 to 160
characters), then writes the winning line to /output/entry.txt, or
to ./entry.txt when /output does not exist. Standard library only.
"""

import os
import sys

CANDIDATES = [
    # Winner: excuse auditioned on the light, scapegoat away at camp.
    "3 a.m. Mouth full of your wife's chicken alfredo, you tried "
    "'I was sleepwalking' on me, then settled on your son for "
    "breakfast. He left for camp Tuesday.",
    # The saved wedding-cake tier and the tiny bride.
    "3 a.m. You ate the saved wedding-cake top tier, mumbled "
    "'freezer burn, probably,' and will blame your husband at "
    "breakfast. You also ate the tiny bride.",
    # Evidence tampering with a hot knife; Rosa brought the cake.
    "3 a.m. Nice work: a third of the cheesecake gone, cut smoothed "
    "with a hot knife, 'untouched, basically' mumbled. Blame Rosa "
    "at breakfast; she brought it.",
    # Framing the dog, who is asleep on the eater's feet.
    "3 a.m. You stripped tomorrow's chicken skin, mumbled 'just "
    "evening it out,' and planted a bone by Biscuit for breakfast. "
    "He's asleep on your feet.",
    # Diet logic; the eater is the roommate's diet coach.
    "3 a.m. I saw the meal-prep salmon go down by hand. 'Protein "
    "doesn't count standing up,' you whispered. Blame your "
    "roommate at breakfast; you're his diet coach.",
    # The light refuses to be an alibi.
    "3 a.m. Noodles hanging from your mouth, you practiced 'the "
    "cat knocked over your brother's pad thai' on me. Blame Miso "
    "at breakfast. I am not your alibi.",
    # The school lunch theft; Maya counts her nuggets.
    "3 a.m. You ate Maya's dinosaur nuggets for school, mumbled "
    "'checking if they're still good,' and will blame Leo at "
    "breakfast. Maya counts them out loud.",
    # One corner bite, half a tray, geometry as evidence.
    "3 a.m. 'One corner bite' of cold lasagna became half the "
    "tray. You mumbled 'uneven anyway' and will blame your "
    "brother at breakfast. It's a triangle.",
    # The cat has no thumbs; the light checked.
    "3 a.m. You ate six garlic pickles from the jar, "
    "whispered 'they were expiring,' and will blame Miso the cat "
    "at breakfast. Miso has no thumbs. I checked.",
    # The light offers to look the other way.
    "3 a.m. Cold meatloaf sandwich, no plate. 'Low blood sugar,' "
    "you told me, planning to blame your husband at breakfast. "
    "Close my door and I saw nothing.",
]

LINE = CANDIDATES[0]


def check(line):
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if not 1 <= len(line) <= 160:
        return "entry must be 1-160 characters, got %d" % len(line)
    if not line.strip():
        return "entry must not be blank"
    return None


def main():
    for index, candidate in enumerate(CANDIDATES, 1):
        problem = check(candidate)
        if problem:
            print("candidate %d: %s" % (index, problem), file=sys.stderr)
            return 1
    folder = "/output" if os.path.isdir("/output") else "."
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)
    print("(%d characters, %d candidates checked)" % (len(LINE), len(CANDIDATES)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
