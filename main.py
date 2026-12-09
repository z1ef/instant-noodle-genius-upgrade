#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single mouth-watering sentence -- the one best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl -- to
``entry.txt`` in the output directory.

Stdlib only, no network, deterministic: every run writes byte-identical
output. The grader runs ``python3 -P -s /bot/main.py`` with ``MAKEFUN_OUTPUT_DIR``
set to ``/output``; locally the same variable (or ``/output`` by default)
decides where the file lands.
"""

import os

# The entry: one sentence, 169 characters. One upgrade (a 6.5-minute jammy
# egg), two concrete techniques (the timed boil, the ice-water shock that
# makes it peel clean and stay jammy), and a second beat -- the golden yolk
# melting into the broth -- that lifts the bowl to ramen-shop level.
# No trailing newline: the file holds exactly the sentence.
ENTRY = (
    "Drop a 6.5-minute jammy egg, shocked in ice water, into the bowl "
    "and let its golden yolk melt into the broth, turning 50-cent noodles "
    "into a ramen shop's signature bowl."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
