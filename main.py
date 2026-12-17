# SPDX-License-Identifier: MIT
"""Group-chat argument ender: a mock-official dessert ruling."""
# Nobody argues with dessert; the ruling trades the feud for a chair.
# Deadpan authority ends feuds faster than another opinion in the pile.
import os
from pathlib import Path
TEXT = (
    "Official ruling: whoever brings dessert picks the holiday "
    "house; everyone else brings a chair and peace."
)
def main():
    assert len(TEXT.split()) <= 25 and "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
