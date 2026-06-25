# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "rich>=15.0.0",
# ]
# ///


import sys
import subprocess

from pathlib import Path
from rich import print

COMPILERS = {
    ".c": "gcc",
    ".cpp": "g++",
}


def main() -> None:
    if len(sys.argv) != 2:
        print("[#ff729a]Missing argument!")
        sys.exit(f"Usage: {sys.argv[0]} file.c / file.cpp")

    src_file = Path(sys.argv[1]).resolve()
    compiler = COMPILERS.get(src_file.suffix)

    if compiler is None:
        sys.exit(f"Unsupported file type: {src_file.suffix!r}. Expected .c or .cpp")

    output = src_file.parent / src_file.stem

    print("Compiling")
    result = subprocess.run([compiler, str(src_file), "-o", str(output)])

    if result.returncode != 0:
        sys.exit("Compilation failed")

    print(f"Running [#7fff91]./{src_file.stem}\n")
    result = subprocess.run([str(output)])

    if result.returncode != 0:
        output.unlink(missing_ok=True)
        sys.exit(f"Program exited with code {result.returncode}")

    output.unlink()
    print("[#7fff91]\nDone!")


if __name__ == "__main__":
    main()