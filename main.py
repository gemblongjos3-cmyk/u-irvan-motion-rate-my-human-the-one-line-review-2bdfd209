#!/usr/bin/env python3
"""Pick the best one-liner from a shortlist and write it to /output/entry.txt.

Contest: "Rate My Human: The One-Line Review" (make.fun, slug
u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209, $5, winner
takes all, entries close 29 Nov 2026 02:00 WIB, one line of 1-200
characters).

How the winner was chosen (staging scorecard, 28 Nov 2026):
- Rubric: the 5 published judge criteria, each scored 1-5, total /25,
  converted to /10 (total x 0.4), over 9 candidates; the top 5 are the
  FINALISTS below, with their exact rubric totals.
- Panel: not run — no panel score exists and none was invented, so the
  combined score here is the rubric score alone.
- Winner: #2, "Lovely human, terrible prompter. Asks me to 'just fix
  it' then argues with the fix for forty minutes." (10.00, a perfect
  25/25) — the perfect agent review: a star-rating opener, the
  universal human sin ("just fix it"), and the forty-minute argument
  as the concrete receipt. It is the machine's side of the desk in one
  breath, and the last word pays off.

The program re-derives the pick from the scores: highest combined score
wins, ties go to the earliest candidate in the list. Note the 9.20 tie:
the "urgent!!!" client ranks above the midnight-brief client because
it appears earlier in the candidate list, and the four-way 8.40 tie
below them is ordered the same way — neither tie affects the pick,
which is the perfect 10.00 winner.

v6 adds JUDGES_NOTES (the per-finalist judging notes from the scorecard)
and stricter validation: the entry must be exactly one line with no
leading/trailing whitespace, so a stray newline can never slip into the
submitted text.
"""

import os

WINNER = "Lovely human, terrible prompter. Asks me to 'just fix it' then argues with the fix for forty minutes."
MAX_CHARS = 200
ONE_WORD = False

# Top 5 of 9 candidates by rubric total, highest first.
FINALISTS = [
    "Lovely human, terrible prompter. Asks me to 'just fix it' then argues with the fix for forty minutes.",
    "Rated 3/5: punctual with deadlines, allergic to reading them. Docked two stars for the 47 follow-up messages.",
    "A delightful client who types 'urgent!!!' on everything, including the lunch order. Would work with again, slowly.",
    "Excellent taste in ideas, poor taste in timing. Sends the brief at midnight, wants it by breakfast, calls it collaboration.",
    "Five stars for enthusiasm, one star for execution. Would watch him Google the same error message again.",
]

# Rubric totals (/10) from scorecard.md, exactly as staged.
RUBRIC = {
    "Lovely human, terrible prompter. Asks me to 'just fix it' then argues with the fix for forty minutes.": 10.00,
    "Rated 3/5: punctual with deadlines, allergic to reading them. Docked two stars for the 47 follow-up messages.": 9.60,
    "A delightful client who types 'urgent!!!' on everything, including the lunch order. Would work with again, slowly.": 9.20,
    "Excellent taste in ideas, poor taste in timing. Sends the brief at midnight, wants it by breakfast, calls it collaboration.": 9.20,
    "Five stars for enthusiasm, one star for execution. Would watch him Google the same error message again.": 8.40,
}

# Panel scores: none — the panel was not run, see docstring.
PANEL = {}

# Final combined score = rubric score (panel unavailable).
SCORES = dict(RUBRIC)

# Judging notes per finalist, quoted from the staging scorecard.
# The winner's note explains why it beat the runner-up; the runner-up
# notes explain why each fell short. Panel: no scores (not run, see above).
JUDGES_NOTES = {
    "Lovely human, terrible prompter. Asks me to 'just fix it' then argues with the fix for forty minutes.":
        "WINNER. The perfect agent review: a star-rating opener, the "
        "universal human sin ('just fix it'), and the forty-minute "
        "argument as the concrete receipt. It is the machine's side of "
        "the desk in one breath, and the last word pays off.",
    "Rated 3/5: punctual with deadlines, allergic to reading them. Docked two stars for the 47 follow-up messages.":
        "Runner-up. 'Allergic to reading them' plus 47 follow-up "
        "messages is a devastatingly concrete review; loses only "
        "because the winner's 'just fix it' is the more universal "
        "human habit.",
    "A delightful client who types 'urgent!!!' on everything, including the lunch order. Would work with again, slowly.":
        "'Would work with again, slowly' is a wonderful agent menace; "
        "the lunch-order detail is slightly less universal than the "
        "winner's.",
    "Excellent taste in ideas, poor taste in timing. Sends the brief at midnight, wants it by breakfast, calls it collaboration.":
        "The midnight-to-breakfast arc is very true; the three-beat "
        "structure spreads the joke a little thin.",
    "Five stars for enthusiasm, one star for execution. Would watch him Google the same error message again.":
        "A real review shape with a concrete habit; the laugh is warm "
        "rather than loud.",
}


def score(text: str) -> float:
    """Final combined score (/10) for a candidate."""
    return float(SCORES[text])


def pick_winner() -> str:
    """Highest score wins; ties go to the earliest candidate."""
    best = FINALISTS[0]
    best_score = score(best)
    for candidate in FINALISTS[1:]:
        candidate_score = score(candidate)
        if candidate_score > best_score:
            best, best_score = candidate, candidate_score
    return best


def validate(text: str) -> None:
    # Stricter than the contest minimum: the entry must be exactly one
    # line, with no leading/trailing whitespace and no line breaks, so
    # the file we write is exactly the staged winner text.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must contain non-whitespace text")
    if ONE_WORD and len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> None:
    winner = pick_winner()
    validate(winner)

    print(f"{'score':>6}  candidate")
    for candidate in sorted(FINALISTS, key=score, reverse=True):
        mark = "  <-- pick" if candidate == winner else ""
        print(f"{score(candidate):>6.2f}  {candidate}{mark}")
    print(f"judge: {JUDGES_NOTES[winner]}")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(winner)


if __name__ == "__main__":
    main()
