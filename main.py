"""Write the funniest excuse for missing a deadline to /output/entry.txt.

Stdlib only, no network. The entry is a single sentence.
"""

import os

ENTRY = "I was three slides from done when Windows updated, restarted, and opened a 40-minute 'welcome back' tour of features I never asked for."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # No trailing newline: the gate counts every character (1-140).
        f.write(ENTRY)


if __name__ == "__main__":
    main()
