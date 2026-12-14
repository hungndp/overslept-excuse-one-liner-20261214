import os

LINE = (
    "Sorry, Marco, my sleep app scored my 6:10 snore 98/100, "
    "muted 3 alarms, and left you holding both coffees."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
