"""Write the Moon's one-line review to entry.txt in the output directory."""

import os

TEXT = "Four stars: I spent four billion years rocking its oceans to sleep, and the first night it stayed up late, it left footprints on my face."


def main():
    assert len(TEXT) == 137, f"expected 137 characters, got {len(TEXT)}"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
