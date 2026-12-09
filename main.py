"""The Funniest Lazy One-Liner.

Writes one joke about being lazy, a single line under 200
characters, to /output/entry.txt. Stdlib only, no network,
fully deterministic: the same line every run.
"""

import os

LINE = (
    "My to-do list and I have an understanding: I write it, "
    "it waits, and neither of us ever brings it up again."
)


def resolve_targets():
    """Output paths to try in order, first success wins."""
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(
        os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
    )
    return targets


def main():
    # Collapse any accidental double spaces so every word pulls
    # toward the laugh, then confirm the line is plain ASCII-safe
    # UTF-8 before it ever reaches the file.
    text = " ".join(LINE.split())
    text.encode("utf-8")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("line must be 1-200 characters")
    last_error = None
    for path in resolve_targets():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text + "\n")
            return 0
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    raise SystemExit(main())
