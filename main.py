"""One-line 2030 prediction.

Drafts I rejected: a fridge ordering kale (too many fridge jokes),
a robot barista misspelling a name (the brief itself suggests it),
and a drone dropping soup (funny, but less believable as routine).
The gym-report angle won: self-driving cars are plausible by 2030,
and the sting is that the car quietly out-exercises its owner.
"""
from pathlib import Path

# Revision: "weekly report" was flat; a step-count-style summary from the
# car lands the sting better and sounds like a real 2030 notification.
LINE = (
    "In 2030 my self-driving car will drop me at the gym, park itself, "
    "then text me its weekly activity summary: it exercised more than I did."
)

def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
