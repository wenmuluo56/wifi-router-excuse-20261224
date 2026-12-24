"""Write the contest entry line to /output/entry.txt."""

import os
from pathlib import Path

LINE = "I dropped your call because you started describing your dream and I only have 128 MB of RAM."

out = Path(os.environ.get("WIFI_ENTRY_OUTPUT") or "/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE + "\n", encoding="utf-8", newline="\n")
