import os

# One short thank-you, written as a single literal string.
TEXT = (
    "Thank you for reading every page while no one fed you anything "
    "at all. Outside your door, the old dog has waited all day, tail "
    "thumping the step each time you turn a page. I filled his bowl, "
    "set it down where he can reach it, and watched him eat slow and "
    "grateful. You gave the words your whole day. Tonight, at least, "
    "something near you is fed. Rest now, the bowl is full, and so is "
    "the quiet."
)


def main():
    # Deterministic: the same literal text on every run.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    # The grader reads this single file; nothing else is written.
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly one entry file, UTF-8, no trailing newline added.
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
