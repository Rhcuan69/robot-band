"""Name the Robot Band — make.fun entry (pure stdlib, deterministic).

Writes one funny robot band name plus a few words on its hit song to
<OUTPUT_DIR>/entry.txt (default /output). No network, no randomness.
"""

import os

ENTRY = (
    "The 404s — hit single 'Page Not Found' went to number one, "
    "but the band never showed up: they couldn't find the venue either."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
