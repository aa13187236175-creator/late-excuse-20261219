"""One-line late excuse, framed as the store listing for the app that wrote it.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os
from pathlib import Path

TEXT = (
    "LateLine turns your worst morning into one perfect excuse: tap once and get a "
    "boss-ready one-liner like \"Sorry I'm late — my alarm clock and I are in a "
    "custody battle over the snooze button, and it won.\" Pick a tone (sheepish, "
    "bold, mysterious), copy the line, and walk in smiling. Download LateLine and "
    "never blame traffic again."
)


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(TEXT) <= 500, len(TEXT)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
