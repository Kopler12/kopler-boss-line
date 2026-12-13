# SPDX-License-Identifier: MIT
# The joke works by shrinking each format until only the delayed solo call remains.
import os
from pathlib import Path

LINE = (
    "That meeting could've been an email, the email could've been a Slack, "
    "and the Slack could've been you deciding alone — which is what you did "
    "anyway, an hour later."
)

def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
