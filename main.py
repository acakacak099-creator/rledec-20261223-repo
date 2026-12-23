from os import environ, listdir

inp = environ.get("MAKEFUN_INPUT_DIR", "/input")
out = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = listdir(inp)[0]
with open(inp + "/" + name, "rb") as f:
    data = f.read()

# Letters in pair order: delete every digit and the trailing LF.
letters = data.translate(None, b"0123456789\n")
# Counts in pair order: turn each letter into a space, then split.
counts = data.translate(bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)).split()

# Most (letter, count) runs repeat across a long line, so cache each
# decoded run the first time it is built and reuse the same bytes.
cache = {}
parts = []
append = parts.append
for letter, count in zip(letters, counts):
    key = (letter, count)
    try:
        append(cache[key])
    except KeyError:
        run = bytes((letter,)) * int(count)
        cache[key] = run
        append(run)

with open(out + "/" + name[:-2] + "out", "wb") as f:
    f.write(b"".join(parts) + b"\n")
