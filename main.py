# Run-length encoder tuned for long lowercase lines: groupby does the
# run detection in C, a bytearray collects the answer without joins,
# and small run counts come from a prebuilt table of byte strings.
import os
from itertools import groupby

COUNT_BYTES = [str(n).encode() for n in range(128)]


def encode_line(raw):
    letters = raw.rstrip(b"\r\n")
    packed = bytearray()
    append = packed.append
    extend = packed.extend
    table = COUNT_BYTES
    for letter, run in groupby(letters):
        append(letter)
        size = len(list(run))
        try:
            extend(table[size])
        except IndexError:
            extend(str(size).encode())
    return packed


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(in_dir + "/" + name, "rb") as fh:
        raw = fh.read()
    try:
        fh = open(out_dir + "/" + name[:-3] + ".out", "wb")
    except FileNotFoundError:
        os.makedirs(out_dir, exist_ok=True)
        fh = open(out_dir + "/" + name[:-3] + ".out", "wb")
    with fh:
        fh.write(encode_line(raw))
        fh.write(b"\n")


main()
