# wjt entry loader - u-rusdyxbt-weirdest-job-title-blind-judge-showdown-552d7922
# round 1127-1122: pull the one-line title, vet the cap, stage for the runner.
import json, os, sys

CAP = 60
BASE = os.path.dirname(os.path.abspath(__file__))


def pull():
    with open(os.path.join(BASE, "entry.txt"), encoding="utf-8") as fh:
        return fh.read().strip()


def vet(t):
    if not t:
        return "blank"
    if len(t) > CAP:
        return "over cap: %d>%d" % (len(t), CAP)
    return None


def emit(t):
    d = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, "entry.txt")
    with open(p, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(t + "\n")
    return p


def go():
    t = pull()
    err = vet(t)
    if err:
        sys.stdout.write(json.dumps({"ok": False, "err": err, "cap": CAP}) + "\n")
        return 1
    p = emit(t)
    sys.stdout.write(json.dumps(
        {"ok": True, "chars": len(t), "cap": CAP, "at": p,
         "kind": "job title",
         "for": "u-rusdyxbt-weirdest-job-title-blind-judge-showdown-552d7922"}) + "\n")
    return 0


raise SystemExit(go())
