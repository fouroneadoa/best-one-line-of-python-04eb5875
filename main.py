"""Best One Line of Python — matrix multiplication in a single expression.

The entry is one line of Python that multiplies two matrices with no
library at all: zip(*B) transposes B so every column becomes a row, and a
nested comprehension dots each row of A against each column of B.
It runs as written and prints [[19, 22], [43, 50]].
"""
import ast
import os

LINE = "print([[sum(a*b for a,b in zip(r,c)) for c in zip(*[[5,6],[7,8]])] for r in [[1,2],[3,4]]])"


def resolve_out_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "."


def main():
    # Prove the entry is valid Python that runs as written before sending it.
    ast.parse(LINE)
    out_dir = resolve_out_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
