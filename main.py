"""One vivid five-minute high-protein snack bowl, in a single line.

Draft candidates:
1. Cottage cheese, berries, granola and honey in a bowl: protein,
   done in five minutes.
2. Greek yogurt, cottage cheese, frozen berries, granola, honey and
   chia in one bowl: cold, creamy, crunchy, done in five minutes.
3. Tuna, white beans, lemon, cucumber and chili crisp, mashed with a
   fork and eaten straight from the bowl.

The second candidate reads like a shopping list rather than a recipe;
it never tells the reader what to actually do with anything.
"""

import os
from pathlib import Path

LINE = (
    "Greek yogurt, cottage cheese, frozen berries, granola, honey "
    "and chia in one bowl: cold, creamy, crunchy, done in five minutes."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
