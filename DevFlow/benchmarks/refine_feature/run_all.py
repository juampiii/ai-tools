"""Runs every scenario with both variants, a few at a time.

Usage: python run_all.py [runs] [workers] [variants] [scenarios]
Defaults: 2 runs, 3 workers, variants "graph,skill". A variant that starts with "graph" runs
the graph and is also the label of its results (for example "graph-v2"). Without a list of
scenarios, all of them run.
"""

import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from common import HERE, RESULTS, SCENARIOS


def run_task(task: tuple[str, str, str]) -> str:
    variant, scenario, run = task
    if (RESULTS / scenario / f"{variant}-{run}" / "summary.json").exists():
        return "already done"
    script = HERE / (
        "run_graph.py" if variant.startswith(("graph", "titleonly")) else "run_skill.py"
    )
    args = [scenario, run] + ([variant] if variant.startswith(("graph", "titleonly")) else [])
    done = subprocess.run(
        [sys.executable, str(script), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=Path(HERE),
        check=False,
    )
    status = done.stdout.strip() or done.stderr.strip()[-300:]
    print(f"{variant} {scenario} {run}: {status}", flush=True)
    return status


def main() -> None:
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    variants = (sys.argv[3] if len(sys.argv) > 3 else "graph,skill").split(",")
    scenarios = sorted(p.name for p in SCENARIOS.iterdir() if p.is_dir())
    if len(sys.argv) > 4:
        scenarios = sys.argv[4].split(",")
    tasks = [
        (variant, scenario, str(run))
        for run in range(1, runs + 1)
        for scenario in scenarios
        for variant in variants
    ]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(run_task, tasks))


if __name__ == "__main__":
    main()
