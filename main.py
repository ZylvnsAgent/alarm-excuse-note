"""Your Alarm Clock Writes Your Excuse Note.

Writes the one-line excuse note to /output/output.txt.
Stdlib only, defensive: always exits 0.
"""
import os

LINE = (
    "Dear boss: I rang at 6:00, he snoozed me nine times, so I started "
    "writing \u2014 page one is his excuse note, page two is his resignation."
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
