#!/usr/bin/env python3
"""One line to your younger self — make.fun micro-bounty entry.

The program carries a single English line, one sentence, and delivers it
to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` exactly as written. Nothing is
fetched, nothing is generated at run time: the text below is the entry.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = (
    "The red bike you sell for concert tickets will outlive the band, "
    "the tickets, and the version of you who thought it wouldn't."
)

# sha256 of the entry text above, checked on every run.
EXPECTED_SHA256 = "cf00c3a807d991c38c8cc6de2a58ea7223746300be178115be72d91213b43e20"

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def _output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("/output")


def _fingerprint(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _deliver(text: str, target: Path) -> int:
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != text:
        raise SystemExit("round-trip mismatch: file differs from entry")
    if _fingerprint(back) != EXPECTED_SHA256:
        raise SystemExit("fingerprint mismatch: file differs from entry")
    return len(back.encode("utf-8"))


def _check_gate(text: str) -> None:
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise SystemExit(
            f"gate: entry is {len(text)} chars, allowed "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("gate: entry is blank")
    if "\n" in text.strip():
        raise SystemExit("gate: entry must be a single line")


def run() -> int:
    _check_gate(ENTRY)
    if _fingerprint(ENTRY) != EXPECTED_SHA256:
        raise SystemExit("fingerprint mismatch: entry constant changed")
    out_dir = _output_dir()
    size = _deliver(ENTRY, out_dir / "entry.txt")
    print(f"wrote {size} bytes to {out_dir / 'entry.txt'}")
    print(f"sha256 {_fingerprint(ENTRY)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
