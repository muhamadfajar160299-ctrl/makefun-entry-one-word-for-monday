"""One Word for Monday — entry program.

Reads the single-word entry from the entry.txt file sitting next to
this script and copies its exact bytes to entry.txt inside the output
directory, so the judge sees precisely the word that was written.
"""

import os


def _script_dir():
    return os.path.dirname(os.path.abspath(__file__))


def _output_dir():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return chosen if chosen else "/output"


def main():
    with open(os.path.join(_script_dir(), "entry.txt"), "rb") as source:
        payload = source.read()

    if not payload.strip():
        raise SystemExit("entry.txt holds no word; refusing to emit a blank entry")

    target_dir = _output_dir()
    os.makedirs(target_dir, exist_ok=True)

    target = os.path.join(target_dir, "entry.txt")
    with open(target, "wb") as sink:
        sink.write(payload)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
