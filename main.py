"""One-line excuse from a grudge-bearing toaster."""

import os

LINE = (
    "Sorry, but you haven't emptied my crumb tray since March — "
    "if I have to live in last spring's bagel ash, your toast can move in too."
)


def main() -> None:
    targets = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    for target in targets:
        try:
            directory = os.path.dirname(target)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
