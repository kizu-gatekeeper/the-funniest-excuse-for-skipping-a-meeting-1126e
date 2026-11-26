"""One meeting excuse, written out to entry.txt for make.fun."""

import os


LINE = "Sorry, I can't make the meeting — my calendar and I are in couples therapy, and it says I keep committing to things I never agreed to."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
