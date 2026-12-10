import os

ENTRY = (
    "The robot pet feeder learned my cat's 5 a.m. scream "
    "and now serves breakfast at 4:58, "
    "so I am the only one still being trained."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
