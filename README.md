# Fastest Run-Length Decoder in Python 3.13 — make.fun bounty entry

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/acakacak099-creator/rledec-20261223-repo/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/acakacak099-creator/rledec-20261223-repo/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Decodes one run-length encoded line (letter + count pairs, e.g. `a3b2c1` → `aaabbc`)
with as little CPU time as possible. No regular expressions: two C-speed
`bytes.translate` passes split the line into its letters and its counts, and each
distinct (letter, count) run is built once and cached, since long lines repeat the
same small runs over and over. The parts are joined once and written with a single
trailing LF.

Reads the one file in `/input` (or `$MAKEFUN_INPUT_DIR`) and writes the matching
`.out` file to `/output` (or `$MAKEFUN_OUTPUT_DIR`), as the grader mounts them.

Verified byte-for-byte against all six public examples in the kit (the two brief
examples, the single `k1000000` pair, the 19-pair edge line, the 72,000-pair
practice line and the full-size 100,000-pair line) under `python3.13 -P -s`.
