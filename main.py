"""Write the one reply that ends any group-chat argument.

At most 25 words: a mock-official ruling nobody read, and whoever
replies next is paying for dinner.
"""

import os

LINE = (
    "Per my last message, which nobody read: dinner is at six, "
    "the debate is closed, and whoever replies next is paying."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
