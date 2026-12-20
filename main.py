"""Write Mom's first text message to entry.txt for the make.fun contest."""

import os

LINE = (
    "Honey it is Mom. Ignore the hair part, that was for your sister. "
    "Hi everyone. You look great. Eat something. Love you."
)
MAX_CHARS = 120


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry must be 1 to {MAX_CHARS} characters, got {len(LINE)}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
