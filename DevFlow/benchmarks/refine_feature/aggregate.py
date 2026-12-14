"""Prints the results as Markdown tables: per run and averaged per scenario and variant."""

import json
from collections import defaultdict
from statistics import mean

from common import RESULTS

LEVELS = ["simple", "normal", "complex", "unseen", "holdout1", "holdout2"]


def load() -> list[dict]:
    rows = []
    for path in sorted(RESULTS.glob("*/*/summary.json")):
        row = json.loads(path.read_text(encoding="utf-8"))
        judge = path.parent / "judge.json"
        row["judge"] = json.loads(judge.read_text(encoding="utf-8")) if judge.exists() else None
        rows.append(row)
    return rows


def main() -> None:
    rows = load()
    print(
        "| Scenario | Variant | Run | Closed | Interactions | Calls | Seconds | In tokens "
        "| Out tokens | Cost ($) | Facts | Invented | Clarity | Testable | Complete |"
    )
    print("|" + " --- |" * 15)
    for row in sorted(
        rows, key=lambda r: (LEVELS.index(r["scenario"]), r["variant"], int(r["run"]))
    ):
        judge = row["judge"]
        facts = f"{judge['facts_covered']}/{judge['facts_total']}" if judge else "-"
        invented = len(judge["invented"]) if judge else "-"
        scores = (judge["clarity"], judge["testable"], judge["complete"]) if judge else ("-",) * 3
        print(
            f"| {row['scenario']} | {row['variant']} | {row['run']} | "
            f"{'yes' if row['closed'] else 'no'} | {row['interactions']} | {row['calls']} | "
            f"{row['seconds']} | {row['input_tokens']} | {row['output_tokens']} | "
            f"{row['cost']} | {facts} | {invented} | {scores[0]} | {scores[1]} | {scores[2]} |"
        )

    groups: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for row in rows:
        groups[(row["scenario"], row["variant"])].append(row)

    print(
        "\n| Scenario | Variant | Runs | Closed | Avg cost ($) | Avg seconds | Avg in+out tokens "
        "| Avg facts covered | Avg invented |"
    )
    print("|" + " --- |" * 9)
    for (scenario, variant), items in sorted(
        groups.items(), key=lambda kv: (LEVELS.index(kv[0][0]), kv[0][1])
    ):
        judged = [i["judge"] for i in items if i["judge"]]
        cover = mean(j["facts_covered"] / j["facts_total"] for j in judged) if judged else None
        invented = mean(len(j["invented"]) for j in judged) if judged else None
        print(
            f"| {scenario} | {variant} | {len(items)} | {sum(i['closed'] for i in items)}/"
            f"{len(items)} | {mean(i['cost'] for i in items):.3f} | "
            f"{mean(i['seconds'] for i in items):.0f} | "
            f"{mean(i['input_tokens'] + i['output_tokens'] for i in items):.0f} | "
            f"{f'{cover:.0%}' if cover is not None else '-'} | "
            f"{f'{invented:.1f}' if invented is not None else '-'} |"
        )


if __name__ == "__main__":
    main()
