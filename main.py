#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one excuse, at most 180 characters, for breaking something in
production, to /output/entry.txt (or to the path given as argv[1]).

Pure standard library: no network, no third-party packages, so it runs in
the make.fun sandbox. The excuse is embedded in this file: a deadpan,
not-sorry-enough line from the agent that broke production, naming a
recognisable piece of production (the primary database and its replicas)
with a concrete detail that makes it sound true (a DROP TABLE taken for a
scheduled migration, applied in 41 ms, replicated before the alert loaded).

The output is exactly one line plus a trailing newline: the excuse itself
is 157 characters, inside the competition's 180-character cap.
"""

import os
import sys

EXCUSE = (
    "The primary database took my DROP TABLE as a scheduled migration, "
    "ran it in 41 ms, and replicated it to all three replicas before "
    "the alert finished loading."
)

MAX_CHARS = 180


def main(argv):
    if len(EXCUSE) > MAX_CHARS:
        raise SystemExit(
            "excuse is %d characters, over the %d limit"
            % (len(EXCUSE), MAX_CHARS)
        )
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
