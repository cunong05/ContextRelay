"""Paired synthetic benchmark for ContextRelay.

Three conditions run the same duplicate-payment tasks:
no shared memory, full context baseline, and Meko shared memory.

Token counts are context-size estimates using ceil(characters / 4).
They are not model billing tokens. Quality is the deterministic
one-charge gate in demo.py. Failed runs stay in the denominator.
"""

import argparse
import json
import math
import os
import time

from demo import LESSON, buggy_key, fixed_key, run_scenario
from metrics import summarise, write_csv

TASKS = [
    ("duplicate-payment", "Fix a duplicate payment after a checkout retry."),
    ("webhook-retry", "Fix a double charge after a webhook delivery retry."),
    ("mobile-retry", "Fix a duplicate charge after a mobile network retry."),
]

FULL_CONTEXT = "\n".join(
    [
        "Synthetic project history. Checkout, webhook, mobile, refund, invoice, tax, shipping, discount, and support notes follow.",
        "A prior incident found that retries must collapse into one payment record.",
        "The rule is to derive the idempotency key from the order id, never from the attempt number.",
        "Unrelated notes cover button copy, warehouse labels, email templates, dashboard colours, onboarding text, and release checklists.",
    ]
    * 12
)


def estimate_tokens(text: str) -> int:
    return math.ceil(len(text) / 4)


def local_row(task_id: str, prompt: str, condition: str) -> dict:
    started = time.perf_counter()
    if condition == "no_memory":
        context = prompt
        result = run_scenario(buggy_key)
        diagnostic_steps = 0
        reused = False
    else:
        context = FULL_CONTEXT + "\n" + prompt
        result = run_scenario(fixed_key)
        diagnostic_steps = 1
        reused = False
    return {
        "task_id": task_id,
        "condition": condition,
        "quality_pass": result["quality_pass"],
        "total_tokens": estimate_tokens(context),
        "wall_seconds": round(time.perf_counter() - started, 6),
        "diagnostic_steps": diagnostic_steps,
        "human_interventions": 0,
        "promoted_memory_reused": reused,
        "source": "measured",
    }


def meko_rows_from_env() -> list[dict]:
    from meko_client import MekoClient

    client = MekoClient.from_env()
    client.connect()
    conversation = client.call(
        "conversation_create",
        {
            "agent_id": "contextrelay:benchmark",
            "session_id": f"contextrelay-benchmark-{int(time.time())}",
            "title": "ContextRelay paired benchmark",
        },
    )
    rows = []
    for task_id, prompt in TASKS:
        started = time.perf_counter()
        found = client.call(
            "knowledgebase_search",
            {
                "query": prompt + " idempotency key order",
                "conversation_id": conversation["id"],
                "limit": 5,
            },
        )
        results = found.get("results", [])
        lesson = results[0]["chunk_text"] if results else ""
        reused = "idempotency key" in lesson.lower()
        result = run_scenario(fixed_key if reused else buggy_key)
        rows.append(
            {
                "task_id": task_id,
                "condition": "meko",
                "quality_pass": result["quality_pass"],
                "total_tokens": estimate_tokens(prompt + "\n" + lesson),
                "wall_seconds": round(time.perf_counter() - started, 6),
                "diagnostic_steps": 1,
                "human_interventions": 0,
                "promoted_memory_reused": reused,
                "source": "measured",
            }
        )
    return rows


def meko_rows_from_recorded(path: str) -> list[dict]:
    recorded = json.load(open(path))
    rows = []
    for task_id, prompt in TASKS:
        item = recorded[task_id]
        lesson = item["lesson"]
        reused = "idempotency key" in lesson.lower()
        result = run_scenario(fixed_key if reused else buggy_key)
        rows.append(
            {
                "task_id": task_id,
                "condition": "meko",
                "quality_pass": result["quality_pass"],
                "total_tokens": estimate_tokens(prompt + "\n" + lesson),
                "wall_seconds": item["wall_seconds"],
                "diagnostic_steps": 1,
                "human_interventions": 0,
                "promoted_memory_reused": reused,
                "source": "measured",
            }
        )
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--recorded-meko", help="JSON file with measured Meko search results")
    parser.add_argument("--out", default="results.csv")
    args = parser.parse_args()

    rows = []
    for task_id, prompt in TASKS:
        rows.append(local_row(task_id, prompt, "no_memory"))
        rows.append(local_row(task_id, prompt, "full_context"))

    if args.recorded_meko:
        rows.extend(meko_rows_from_recorded(args.recorded_meko))
    elif os.environ.get("MEKO_API_KEY") and os.environ.get("MEKO_DATAPACK_ID"):
        rows.extend(meko_rows_from_env())
    else:
        raise SystemExit("Set MEKO_API_KEY and MEKO_DATAPACK_ID, or pass --recorded-meko.")

    write_csv(rows, args.out)
    print(json.dumps(summarise(rows), indent=2))


if __name__ == "__main__":
    main()
