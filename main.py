import os

LINE = (
    "Day three: the five-minute task has adopted me and now feeds "
    "me smaller tasks twice a day."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
