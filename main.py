"""A fridge, awake at 3am, texting the person who keeps visiting it."""

import os
from pathlib import Path


# The message is assembled from three beats: the visit count,
# the witness in the door shelf, and the fridge's actual request.
BEATS = {
    "visit": "3:07am. Fourth visit, still ate nothing.",
    "witness": "The pickle jar is facing the wall like it saw something.",
    # The needy closer: the fridge has watched this audition all week.
    "plea": "Finish the cheese you keep auditioning.",
}


def compose_text() -> str:
    """Join the fridge's beats into one tight text message."""
    ordered = [BEATS["visit"], BEATS["witness"], BEATS["plea"]]
    return " ".join(ordered)


def deliver(message: str) -> Path:
    """Write the single-line entry where the grader expects it."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(message + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    deliver(compose_text())
