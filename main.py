"""Writes the one-line late excuse entry for this bounty."""

from os import environ
from pathlib import Path

# One sentence only: the lock sets the scene, the star rating lands the beat.
EXCUSE = (
    "Sorry I'm late — my smart lock locked me out, "
    "then asked me to rate the experience from one to five stars."
)


def main() -> None:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "."))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
