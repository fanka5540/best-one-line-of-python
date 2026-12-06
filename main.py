"""Contest entry for "Best One Line of Python".

The entry itself is one line of Python: a self-contained recursive
list-flattener with no imports and no def statement, which flattens any nesting
and prints [1, 2, 3, 4, 5, 6] when run. This program writes that line
to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "print((lambda f: f(f, [[1,[2,3]],4,[5,[6]]]))(lambda s,l:[x for i in l for x in (s(s,i) if isinstance(i,list) else [i])]))"
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
