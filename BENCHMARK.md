# Paired benchmark

Run date: 17 December 2026. Synthetic tasks only. Raw rows are in results.csv.

## Method

Three duplicate-payment variants ran under three conditions:

1. No shared memory: task prompt only, per attempt idempotency key.
2. Full context: synthetic project history plus task prompt, order based key.
3. Meko: task prompt plus the promoted lesson retrieved from shared Meko knowledge, order based key.

Quality is the deterministic one-charge gate in demo.py. Failed runs stay in the denominator.

Token counts are context-size estimates using ceil(characters / 4). They are not model billing tokens and must not be presented as vendor token savings.

Meko wall time in the recorded run includes a fresh MCP client startup for each search. Local conditions have no network call, so wall time is not an equal-latency comparison.

## Results

| Condition | Runs | Quality pass | Median estimated context tokens among passing runs |
| --- | ---: | ---: | ---: |
| No shared memory | 3 | 0/3 | Not applicable |
| Full context | 3 | 3/3 | 1270 |
| Meko | 3 | 3/3 | 86 |

At equal quality in this small synthetic benchmark, Meko used about 93 percent fewer estimated context tokens than the full-context baseline. This is a three-task demo measurement, not a general performance claim.

Meko retrieval rerank scores were 0.9950, 0.9995, and 0.9541 for the three tasks.

## Reproduce

Set MEKO_API_KEY and MEKO_DATAPACK_ID for your own free Meko account, promote the lesson with run_demo.py, then run:

python3 benchmark.py --out results.csv
