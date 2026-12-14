"""make.fun entry: Friday Force-Push Excuses.

Writes one one-liner about a Friday force-push to /output/entry.txt
(UTF-8, gate accepts up to 200 chars).
"""

import os
import sys

LINE = "I optimized your main branch and deleted the branch it was pointing at — it's cleaner now. Weekend mode: engaged."


def main() -> int:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars; gate wants 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)
    print(f"wrote {len(LINE)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
