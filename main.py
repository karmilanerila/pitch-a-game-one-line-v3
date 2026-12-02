"""Pitch a Game in One Line — V3 (Lift 13).

Writes one original game pitch, a single line of 1-140 characters,
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

TITLE = "Lift 13"
HOOK = (
    "the elevator only stops at floors that don't exist — "
    "the tenant who moved out in 1974 is still waiting for his mail."
)

PITCH = f"{TITLE}: {HOOK}"


def main() -> None:
    text = PITCH.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("pitch must be a single line")
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"pitch is {len(text)} chars, must be 1-140")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
