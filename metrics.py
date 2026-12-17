"""Paired metrics for ContextRelay.

Three conditions per task: no shared memory, full context baseline,
and Meko shared memory. Failed runs stay in the denominator. Only
measured runs are written to CSV. Simulation rows are labelled and
never mixed with measured rows.
"""

import csv
import statistics

FIELDS = [
    "task_id",
    "condition",
    "quality_pass",
    "total_tokens",
    "wall_seconds",
    "diagnostic_steps",
    "human_interventions",
    "promoted_memory_reused",
    "source",
]


def summarise(rows: list[dict]) -> dict:
    measured = [r for r in rows if r["source"] == "measured"]
    summary = {}
    for condition in ("no_memory", "full_context", "meko"):
        group = [r for r in measured if r["condition"] == condition]
        if not group:
            continue
        passed = [r for r in group if r["quality_pass"]]
        summary[condition] = {
            "runs": len(group),
            "quality_pass_rate": len(passed) / len(group),
            "tokens_per_passing_run": (
                sum(r["total_tokens"] for r in group) / len(passed) if passed else None
            ),
            "median_tokens_passing": (
                statistics.median(r["total_tokens"] for r in passed) if passed else None
            ),
            "median_wall_seconds": statistics.median(r["wall_seconds"] for r in group),
        }
    return summary


def write_csv(rows: list[dict], path: str) -> None:
    with open(path, "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
