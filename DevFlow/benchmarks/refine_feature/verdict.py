"""Compares graph and skill with a paired bootstrap, following results-final/criteria.md.

Usage: python verdict.py
A run without a story counts as covering no fact.
"""

import json
import random
import sys
from statistics import mean

from common import RESULTS

SAMPLES = 10000
HOLDOUT = ("holdout1", "holdout2")


def load_pairs(first: str = "graph", second: str = "skill") -> dict[str, list[tuple[dict, dict]]]:
    pairs: dict[str, list[tuple[dict, dict]]] = {}
    for path in sorted(RESULTS.glob(f"*/{first}-*/summary.json")):
        other = path.parent.parent / path.parent.name.replace(first, second) / "summary.json"
        if not other.exists():
            continue
        rows = []
        for summary_path in (path, other):
            row = json.loads(summary_path.read_text(encoding="utf-8"))
            judge = summary_path.parent / "judge.json"
            data = json.loads(judge.read_text(encoding="utf-8")) if judge.exists() else None
            row["coverage"] = data["facts_covered"] / data["facts_total"] if data else 0.0
            row["invented"] = len(data["invented"]) if data else None
            for score in ("clarity", "testable", "complete"):
                row[score] = data[score] if data else None
            row["ready"] = int(row["closed"])
            row["turn_seconds"] = row["seconds"] / (row["interactions"] + 1)
            rows.append(row)
        pairs.setdefault(path.parent.parent.name, []).append((rows[0], rows[1]))
    return pairs


def interval(pairs: dict[str, list[tuple[dict, dict]]], key: str) -> str:
    diffs = {
        name: [g[key] - s[key] for g, s in runs if g[key] is not None and s[key] is not None]
        for name, runs in pairs.items()
    }
    diffs = {name: values for name, values in diffs.items() if values}
    names = list(diffs)
    rng = random.Random(1)
    means = []
    for _ in range(SAMPLES):
        chosen = rng.choices(names, k=len(names))
        means.append(mean(mean(rng.choices(diffs[n], k=len(diffs[n]))) for n in chosen))
    means.sort()
    low, high = means[int(SAMPLES * 0.025)], means[int(SAMPLES * 0.975)]
    observed = mean(mean(v) for v in diffs.values())
    return f"{observed:+.3f} [{low:+.3f}, {high:+.3f}]"


def table(title: str, pairs: dict[str, list[tuple[dict, dict]]]) -> None:
    print(f"\n### {title}\n")
    print("| Measure | Graph | Skill | Graph - skill (95 % interval) |\n| --- | --- | --- | --- |")
    keys = [
        "coverage",
        "invented",
        "clarity",
        "testable",
        "complete",
        "ready",
        "cost",
        "seconds",
        "turn_seconds",
        "interactions",
        "questions",
    ]
    for key in keys:
        averages = []
        for side in (0, 1):
            values = [p[side][key] for runs in pairs.values() for p in runs]
            averages.append(mean(v for v in values if v is not None))
        print(f"| {key} | {averages[0]:.3f} | {averages[1]:.3f} | {interval(pairs, key)} |")


def main() -> None:
    if len(sys.argv) > 2:
        first, second = sys.argv[1:3]
        print(f"Columns: Graph = {first}, Skill = {second}")
        table("All scenarios", load_pairs(first, second))
        return
    pairs = load_pairs()
    table("All scenarios", pairs)
    table("Holdout scenarios only", {k: v for k, v in pairs.items() if k in HOLDOUT})

    print("\n### Per scenario: coverage, invented, cost (graph / skill)\n")
    for name, runs in pairs.items():
        cells = []
        for key in ("coverage", "invented", "ready", "cost"):
            g = mean(p[0][key] or 0 for p in runs)
            s = mean(p[1][key] or 0 for p in runs)
            cells.append(f"{key} {g:.2f}/{s:.2f}")
        print(f"- {name} ({len(runs)} runs): {', '.join(cells)}")

    print("\n### Blind head-to-head (judgements won)\n")
    files = list((RESULTS / "pairwise").glob("*.json"))
    votes = [(f.stem, json.loads(f.read_text(encoding="utf-8"))) for f in files]
    for criterion in ("fidelity", "clarity", "usefulness", "overall"):
        counts = {k: sum(v[criterion] == k for _, v in votes) for k in ("graph", "skill", "tie")}
        holdout = {
            k: sum(v[criterion] == k for n, v in votes if n.startswith(HOLDOUT))
            for k in ("graph", "skill", "tie")
        }
        print(f"- {criterion}: {counts} (holdout: {holdout})")

    print("\n### Behaviour probes (passed)\n")
    totals: dict[str, list[bool]] = {}
    for path in sorted((RESULTS / "probes").glob("*/verdict.json")):
        probe, variant, _run = path.parent.name.split("-")
        passed = json.loads(path.read_text(encoding="utf-8"))["pass"]
        totals.setdefault(f"{probe} {variant}", []).append(passed)
    for name, values in totals.items():
        print(f"- {name}: {sum(values)}/{len(values)}")


if __name__ == "__main__":
    main()
