"""Hand in the quote post address for the GoBull.ai waitlist entry.

This entry is a quote post about the GoBull.ai waitlist: up to 2%
StockBack, a free Mystery Stock Box, and stocks, crypto, and
prediction markets in one place. The program hands in the post
address by copying POST.json to the output directory.
"""

import json
import os
import re
import shutil
import sys
from pathlib import Path

POST_URL_RE = re.compile(r"^https://x\.com/[A-Za-z0-9_]+/status/[0-9]+$")


def find_post_json() -> Path:
    bot_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", "/bot"))
    candidate = bot_dir / "POST.json"
    if candidate.is_file():
        return candidate
    return Path(__file__).resolve().parent / "POST.json"


def main() -> int:
    source = find_post_json()
    if not source.is_file():
        print(f"POST.json not found: {source}", file=sys.stderr)
        return 1
    data = json.loads(source.read_text(encoding="utf-8"))
    url = data.get("url", "")
    if not POST_URL_RE.match(url):
        print(f"invalid post URL: {url!r}", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "POST.json")
    print(url)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
