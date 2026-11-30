#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "One Word for Monday": Alarmageddon - the Monday
morning alarm as the end of the world, in a single word.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = "Alarmageddon"
TEXT = LINE + "\n"
MAX_CHARS = 20


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if " " in body or "\n" in body or "\r" in body:
        raise ValueError("entry must be a single word")


def entry_bytes() -> bytes:
    """Return the exact bytes the grader reads from entry.txt."""
    payload = TEXT.encode("utf-8")
    if not payload.endswith(b"\n"):
        raise ValueError("entry must end with a newline")
    if len(payload) < 2:
        raise ValueError("entry is empty")
    return payload


def render() -> bytes:
    """Build the artifact payload for this entry.

    The whole entry is one coined word: the Monday alarm fused with
    the end of the world. Rendering is a pure function of the fixed
    text above, so two runs always produce byte-identical output
    for the grader, with no clock, network or randomness involved.
    """
    validate(TEXT)
    payload = entry_bytes()
    if payload.decode("utf-8") != TEXT:
        raise ValueError("rendered payload drifted from the entry text")
    return payload


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(render())


if __name__ == "__main__":
    main()
