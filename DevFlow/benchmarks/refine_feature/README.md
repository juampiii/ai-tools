# Benchmark: refine-feature graph vs skill

Compares the DevFlow `refine-feature` graph with the `refine-feature` skill on three
scenarios (`simple`, `normal`, `complex`). The report is in
[docs/refine-feature-comparison.md](../../docs/refine-feature-comparison.md).

Requirements: the Claude CLI logged in with a subscription (no `ANTHROPIC_API_KEY` is used),
the user-level `refine-feature` skill installed, and `uv sync` in `DevFlow`.
A full run makes dozens of real model calls and uses the allowance of that account.

```powershell
cd DevFlow
uv run python benchmarks/refine_feature/run_all.py 2 3   # runs per cell, parallel workers
uv run python benchmarks/refine_feature/judge.py         # scores each story, blind to the variant
uv run python benchmarks/refine_feature/aggregate.py     # Markdown tables
```

- `scenarios/<level>/`: `context.md` (tracker extract), `facts.md` (what the simulated product
  owner knows) and `scenario.json`.
- `run_graph.py` and `run_skill.py <scenario> <run>`: one run of each variant.
- `results/<scenario>/<variant>-<run>/`: `summary.json`, the generated story and `judge.json`.

## Final evaluation

The last comparison adds two scenarios written without seeing the graph, a blind head-to-head,
probes of the behaviour rules and a paired bootstrap. Its results are in `results-final/`.

```powershell
$env:BENCH_RESULTS = "$PWD\benchmarks\refine_feature\results-final"
uv run python benchmarks/refine_feature/run_all.py 4 4     # skips finished runs
uv run python benchmarks/refine_feature/probes.py 3 4
uv run python benchmarks/refine_feature/judge.py
uv run python benchmarks/refine_feature/pairwise.py
uv run python benchmarks/refine_feature/audit_po.py
uv run python benchmarks/refine_feature/verdict.py
uv run python benchmarks/refine_feature/sensitivity.py
```
