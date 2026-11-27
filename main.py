"""r44 wjt entry stage: read the title, check the cap, hand it to the scorer."""

import json
import os
from pathlib import Path

BOUNTY = "u-rusdyxbt-weirdest-job-title-blind-judge-showdown-552d7922"
CAP = 60


def stage():
    here = Path(__file__).resolve().parent
    title = (here / "entry.txt").read_text(encoding="utf-8").strip()
    if not title or len(title) > CAP:
        print(json.dumps({"ok": False, "slug": BOUNTY, "chars": len(title), "cap": CAP}))
        raise SystemExit(2)
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(title + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"ok": True, "slug": BOUNTY, "chars": len(title), "wrote": str(dest)}))


stage()

STAMP = "r44-wjt"
print(json.dumps({"stamp": STAMP, "final": True}))
