#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry program.

Writes one forecast line (at most 140 characters) to /output/entry.txt,
or to the directory named by MAKEFUN_OUTPUT_DIR, or to an explicit
path passed as the first argument. Deterministic: the same line every run.

The line: one photographable scene from the 2027 economic crisis — a
job-fair queue stretching past a food bank, with a sign quoting the
applicant-to-job ratio. Jobs are the shock's trace: late 2026 already
showed a jobs report of -6,000 against +90,000 expected, and Bitcoin
fell from $51,027 to $40,833 in a single December waterfall before
bouncing to ~$46,500. The forecast extrapolates that fragility one
season forward, not a generic doomsday list.
"""

import os
import sys

LINE = "By spring 2027, the job-fair line stretches past the food bank, and the sign reads: '1,400 applicants, 12 jobs.'"


def main() -> None:
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
