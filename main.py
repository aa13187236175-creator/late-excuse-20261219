import os

TEXT = (
    "Excuse-o-Matic: tap once, arrive fashionably explained. "
    "Pick your vibe — traffic, tech, or total chaos — and get a polished late excuse in seconds. "
    "Try: \"My elevator stopped on every floor to applaud my outfit, and I simply could not rush the ovation.\" "
    "Save favorites, copy in one tap, and sound serenely unbothered even when your morning was pure chaos. "
    "Download Excuse-o-Matic today and turn every late arrival into a grand entrance!"
)

def main():
    assert 0 < len(TEXT) <= 500, len(TEXT)
    assert "Download" in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
