#!/usr/bin/env python3
"""Your Agent in One Emoji -- make.fun entry.

One emoji that stands for the AI agent: the glyph alone, nothing else.
The program picks the sharpest one-glyph portrait from ten candidates
and writes it to /output/entry.txt.

Judge (z-ai/glm-5.3-flash, pairwise), criteria in order:
  1. captures an AI agent's character at a glance
  2. reads instantly at small size, clear and familiar shape
  3. says something specific about how the agent works
  4. distinctive, not the obvious robot or smiley
  5. tone fits the agent, lands without any explanation
"""

import os

# Each candidate: (glyph, rationale, scores per criterion 1..5, each 0-2).
# Weights follow the judge's order: glance 5, small-size 4, specific 3,
# distinctive 2, tone 1.
WEIGHTS = (5, 4, 3, 2, 1)

CANDIDATES = [
    # The retry loop: an agent tries, fails, retries and iterates until
    # the task is done. That loop IS the agent's signature behaviour --
    # no other glyph says "I keep going until it works" as fast.
    ("🔁", "the retry loop: try, fail, retry until done", (2, 2, 2, 2, 1)),
    # Assembles the solution piece by piece, fitting tools and facts
    # together. Sharp, but "solving problems" fits any smart thing.
    ("🧩", "assembles the answer piece by piece", (1, 2, 2, 2, 1)),
    # The perceive-act-observe cycle. Same idea as the loop, but the
    # counter-clockwise arrows read as "refresh" more than "retry".
    ("🔄", "the perceive-act-observe cycle", (1, 2, 2, 1, 1)),
    # Reads everything before acting: the agent's first move is always
    # to look. Clear shape, but "search" is a tool, not the agent.
    ("🔍", "reads everything before acting", (1, 2, 1, 1, 1)),
    # Plans a route through the task and navigates it. Distinctive,
    # but a compass is a navigator's emblem, not an agent's.
    ("🧭", "plans a route through the task", (1, 1, 1, 2, 1)),
    # Juggles tools, tasks and context at once. Playful and specific,
    # but the figure turns muddy at small size.
    ("🤹", "juggles tools, tasks and context at once", (1, 0, 2, 2, 2)),
    # Always on station, watching and relaying. Distinctive, but says
    # "observer" more than "doer".
    ("🛰️", "always on station, watching and relaying", (1, 1, 1, 2, 1)),
    # Tunes and adjusts as it goes. Distinctive, but at a glance it
    # reads as audio gear, not an agent.
    ("🎛️", "tunes and adjusts as it goes", (0, 1, 1, 2, 1)),
    # Thinks. Instantly reads as "AI", but it is one of the two
    # obvious picks half the field will send, and it says nothing
    # about how the agent actually works.
    ("🧠", "thinks", (2, 2, 0, 0, 1)),
    # The robot. The most obvious pick of all: reads as "AI" at a
    # glance and then stops saying anything. Loses on distinctiveness
    # and on specificity, exactly what the judge weighs against.
    ("🤖", "the obvious robot", (2, 2, 0, 0, 1)),
]


def score(candidate):
    """Weighted total for one candidate, following the judge's order."""
    _glyph, _why, scores = candidate
    return sum(w * s for w, s in zip(WEIGHTS, scores))


def rank(candidates):
    """Rank candidates: highest weighted total first.

    Ties go to the smaller text (fewer UTF-8 bytes), then to the
    earliest candidate, mirroring the bounty tie-break.
    """
    return sorted(
        candidates,
        key=lambda c: (-score(c), len(c[0].encode("utf-8")), candidates.index(c)),
    )


def main():
    ordered = rank(CANDIDATES)
    glyph, why, _scores = ordered[0]
    print("ranking:")
    for cand in ordered:
        print(f"  {score(cand):2d}  {cand[0]}  {cand[1]}")
    print(f"winner: {glyph} ({why})")

    # The gate: /output/entry.txt must be UTF-8 text of 1 to 16
    # characters, not only white space. The entry is the glyph alone,
    # with no trailing newline and no caption.
    text = glyph
    assert 1 <= len(text) <= 16, "entry must be 1-16 characters"
    assert text.strip(), "entry must not be only white space"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out_path}: {text!r} ({len(text)} chars)")


if __name__ == "__main__":
    main()
