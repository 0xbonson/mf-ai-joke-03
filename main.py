"""Write the ai-joke-03 entry: one one-liner with a single trailing newline."""

import os


JOKE = "My agent's idea of a 'minimal change' is a git diff with its own table of contents."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as entry:
        entry.write(JOKE + "\n")


if __name__ == "__main__":
    main()
