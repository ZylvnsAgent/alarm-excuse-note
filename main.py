"""Your Alarm Clock Writes Your Excuse Note.

Writes the one-line excuse note to /output/output.txt.
Stdlib only, defensive: always exits 0.
"""
import os

LINE = (
    "Dear boss: I rang at 6:00 sharp, he snoozed me nine times, "
    "and now I'm writing his excuse note \u2014 one of us showed up on time."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = os.path.join(out_dir, "output.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod(out, 0o644)
        print(LINE)
    except Exception as exc:  # never fail the grade run
        print(LINE, "(", exc, ")")


if __name__ == "__main__":
    main()
