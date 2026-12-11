"""Runs every scenario with both variants, a few at a time.

Usage: python run_all.py [runs] [workers]   (defaults: 2 runs, 3 workers)
"""

import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from common import HERE, SCENARIOS


def run_task(task: tuple[str, str, str]) -> str:
    variant, scenario, run = task
    script = HERE / f"run_{variant}.py"
    done = subprocess.run(
        [sys.executable, str(script), scenario, run],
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
    scenarios = sorted(p.name for p in SCENARIOS.iterdir() if p.is_dir())
    tasks = [
        (variant, scenario, str(run))
        for run in range(1, runs + 1)
        for scenario in scenarios
        for variant in ("graph", "skill")
    ]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(run_task, tasks))


if __name__ == "__main__":
    main()
