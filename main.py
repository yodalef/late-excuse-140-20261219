"""Emit the late-to-work excuse for the make.fun one-line contest."""

import os
from pathlib import Path

# The line itself: a setup that sounds responsible, then the twist.
# Sayable to a boss with a straight face, which is half the joke.
EXCUSE = (
    "Sorry I'm late - I left on time, but my reflection in the elevator "
    "looked so tired that I went back to bed to apologize to it."
)
MAX_CHARS = 140


def deliver() -> None:
    if not 1 <= len(EXCUSE) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(EXCUSE)} chars, limit is {MAX_CHARS}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    print(len(EXCUSE))


if __name__ == "__main__":
    deliver()
