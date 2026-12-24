"""Write the contest entry line to /output/entry.txt."""

import os
from pathlib import Path

LINE = "I dropped your call because my ex is back on 2.4 GHz. The microwave."

out = Path(os.environ.get("WIFI_ENTRY_OUTPUT") or "/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE + "\n", encoding="utf-8", newline="\n")
