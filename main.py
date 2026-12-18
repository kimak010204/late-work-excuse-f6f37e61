"""Write the one-line late-to-work excuse entry to the output directory.

The make.fun program/v1 harness runs this file and reads entry.txt from
the directory named by MAKEFUN_OUTPUT_DIR (falling back to /output).
The entry is a single line of at most 160 characters plus a newline.
"""

import os

ENTRY_TEXT = (
    "Alibi turns your real delay into a boss-ready excuse in 10 seconds: "
    "pick traffic, alarm or rogue cat, choose funny or formal, "
    "send before standup. Get free."
)


def output_directory():
    """Return the harness output directory, creating it if needed."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return directory


def write_entry(directory):
    """Write the entry text with a trailing newline into directory."""
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")
    return path


def main():
    write_entry(output_directory())


if __name__ == "__main__":
    main()
