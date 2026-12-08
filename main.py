"""BTC forecast for tomorrow (make.fun bounty).

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
one price call, the thesis behind it, and the level at which the idea
is wrong. The judge ranks the sharpness of the argument, not the call
that lands closest. The brief wants one or two sentences naming the
key catalyst and an exact invalidation level that can be checked.

Deterministic: no network, no clock, no randomness. The entry text is
one constant at the top, so it is easy to change.
"""
import os
from pathlib import Path

# --- The entry (edit this constant to change the forecast) ---
# Grounded on Bang Andri's SMC m15 read, 7 Dec 2026 ~21:32 WIB:
# bearish structure; BTC failed to close above LH 47,830 four times;
# the 21:30 candle's low 46,043.6 dipped into the TP zone
# 45,830.8-46,122.8, so $46,100 is the upper end of that tested zone.
TEXT = (
    "BTC $46,100 tomorrow. Thesis: Bitcoin keeps getting rejected "
    "under $47,830 and already dipped into the high $45,000s, so it "
    "should settle near that tested level. Invalidation: Wrong if "
    "Bitcoin closes the day above $47,830."
)


# The bounty gates one short text: 1-400 UTF-8 characters, not only
# white space. Fail loudly instead of submitting an entry the gate
# would refuse.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 400


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not text.strip():
        raise ValueError("entry text must not be only white space")
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    # Read it back and confirm what was written is exactly the text.
    written = target.read_text(encoding="utf-8")
    assert written == TEXT, "entry.txt does not match the validated text"
    print(TEXT)
    print(f"chars={len(TEXT)}")


if __name__ == "__main__":
    main()
