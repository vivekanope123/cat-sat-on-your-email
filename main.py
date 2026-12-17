"""Cat's out-of-office auto-reply: one line, written to entry.txt."""

import os

LINE = (
    "My human is on vacation and left me in charge — their first mistake. "
    "Your email has been read, judged, and sat on. For emergencies, rattle "
    "the treat tin and I may open one eye."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
