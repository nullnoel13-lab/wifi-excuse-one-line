"""Write the Wi-Fi excuse line to /output/entry.txt."""

import os

LINE = (
    "Sorry I dropped you: that red blink was me tapping out after "
    "the baby monitor moved onto channel 6."
)


def main() -> None:
    # Gate from the kit: one line of 1-200 characters, not only whitespace.
    if not 1 <= len(LINE) <= 200 or not LINE.strip() or "\n" in LINE:
        raise ValueError(f"entry must be one line of 1-200 characters, got {len(LINE)}")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
