"""Post-hoc checks: results without product owner errors, and the head-to-head intervals.

Usage: python sensitivity.py
"""

import json
import re
import sys
from statistics import mean

sys.path.insert(0, "benchmarks/refine_feature")
import verdict as v

R = v.RESULTS
pairs = v.load_pairs()


def audit(scn, variant, run, key):
    d = json.loads((R / scn / f"{variant}-{run}" / "po_audit.json").read_text(encoding="utf-8"))
    return sum(len(r[key]) for r in d["replies"])


for key in ("unsupported", "missed_facts"):
    for variant in ("graph", "skill"):
        vals = [audit(s, variant, str(r), key) for s in pairs for r in range(1, 5)]
        print(key, variant, "total", sum(vals), "runs affected", sum(x > 0 for x in vals))


def filtered(bad):
    return {
        s: [(g, k) for g, k in runs if not bad(s, g["run"])]
        for s, runs in pairs.items()
        if any(not bad(s, g["run"]) for g, k in runs)
    }


clean = filtered(lambda s, r: any(audit(s, x, r, "unsupported") for x in ("graph", "skill")))
print("\nwithout pairs with a wrong PO answer:", sum(map(len, clean.values())), "pairs")
for m in ("coverage", "invented"):
    print(
        m,
        [round(mean(p[i][m] for x in clean.values() for p in x), 3) for i in (0, 1)],
        v.interval(clean, m),
    )
clean = filtered(
    lambda s, r: any(
        audit(s, x, r, "unsupported") or audit(s, x, r, "missed_facts") >= 3
        for x in ("graph", "skill")
    )
)
print("\nalso without pairs with 3+ missed facts:", sum(map(len, clean.values())), "pairs")
for m in ("coverage", "invented"):
    print(
        m,
        [round(mean(p[i][m] for x in clean.values() for p in x), 3) for i in (0, 1)],
        v.interval(clean, m),
    )

votes = {}
for f in (R / "pairwise").glob("*.json"):
    scn, run, order = f.stem.split("-")
    votes.setdefault(scn, {}).setdefault(run, []).append(json.loads(f.read_text(encoding="utf-8")))
print("\nhead-to-head share for graph minus skill, per scenario then bootstrap")
POINTS = {"graph": 1, "skill": -1, "tie": 0}
for c in ("fidelity", "clarity", "usefulness", "overall"):
    fake = {
        s: [({"x": mean(POINTS[d[c]] for d in ds)}, {"x": 0}) for ds in runs.values()]
        for s, runs in votes.items()
    }
    print(
        c, v.interval(fake, "x"), {s: round(mean(p[0]["x"] for p in r), 2) for s, r in fake.items()}
    )

print("\nstories")
for variant in ("graph", "skill"):
    lengths, spanish, ready = [], 0, 0
    for f in R.glob(f"*/{variant}-*/summary.json"):
        s = json.loads(f.read_text(encoding="utf-8"))
        text = (f.parent / s["story"]).read_text(encoding="utf-8")
        lengths.append(len(text.split()))
        spanish += bool(re.search("¿", text))
        status = re.search(r"\*\*Status:\*\*(.*)", text)
        ready += bool(s["closed"])
        if s["closed"] and status and "/" in status.group(1):
            print("unfilled status", f)
    print(
        variant,
        "words",
        round(mean(lengths)),
        "stories with Spanish questions",
        spanish,
        "ready",
        ready,
        "of",
        len(lengths),
    )
for f in sorted(R.glob("*/skill-*/log.json")):
    t = f.read_text(encoding="utf-8")
    if "Yes, close the story" in t or "Quiero parar" in t:
        s = json.loads((f.parent / "summary.json").read_text(encoding="utf-8"))
        print(
            f.parent.parent.name,
            f.parent.name,
            "yes-close" if "Yes, close" in t else "close-now",
            "ready" if s["closed"] else "not ready",
        )
