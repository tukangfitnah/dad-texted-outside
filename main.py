# SPDX-License-Identifier: 0BSD
"""Write the one-line snooze excuse entry to entry.txt.

Deterministic, standard library only, no network. The output directory
comes from MAKEFUN_OUTPUT_DIR and defaults to /output.
"""

import os

# Revision: guard the 120-character gate locally so a future edit to LINE
# fails loudly here instead of silently at judging time.
LINE = "At 6:07 Dad texted 'outside,' so I hit snooze; nine minutes before I see what he backed into this time."
assert "\n" not in LINE and 0 < len(LINE) <= 120


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
