import os

LINE = "I set 14 alarms; my toddler found the phone at 5:12, renamed me 'Do Not Disturb,' and guarded it till noon."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
