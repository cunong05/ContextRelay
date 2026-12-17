# ContextRelay

One governed project memory for every coding agent, built on the Meko Context Engine for ContextCon Theme 01, One Memory, Every Coding Agent.

ContextRelay gives a team of coding agents one shared memory through Meko. A standard, bug fix, failed approach, or architecture decision learned by one agent is retrieved by the next agent before it starts work, with provenance and a decision trace.

## How it works

1. Recall before work. An agent queries Meko for relevant standards, prior fixes, failed approaches, and open decisions before starting a task.
2. Record while working. The agent stores its conversation, artifacts, and a short decision trace.
3. Promote lessons. A verified lesson is promoted from private memory to Collective Memory by a human, with evidence attached.
4. Resolve conflicts openly. A newer verified lesson supersedes an older one. Nothing is silently overwritten.

## Demo scenario

The Second Shift. Synthetic demo data only.

Agent A fixes a duplicate payment bug caused by an idempotency key generated per attempt instead of per order. The lesson is promoted to shared memory. Agent B, in a fresh session with no local history, fixes a related variant by retrieving the promoted lesson first. Agent C reviews the decision trace.

## Meko usage

- Conversations: raw agent sessions as the evidence layer.
- Memory: durable facts with stable prefixes such as FIX and DECISION.
- Learning: promotion candidates reviewed by a human.
- Knowledge: project standards and runbooks searched by every agent.
- Artifacts: patches and test reports stored whole, addressed by hash.
- Decision tracing: retrieval, promotion, and reasoning audit trail.

## Web UI

Open index.html in a browser, or use the GitHub Pages deployment when enabled. The page is a synthetic quality gate simulation that mirrors demo.py. It does not contain credentials and does not call Meko from the browser. The live Meko proof runs from run_demo.py with your own free Meko account.

## Setup

Requires Python 3.11 or newer and a free Meko account.

1. Create a datapack at https://cloud.mekodata.ai
2. Copy .env.example to .env and fill in your own values, then load them into your shell environment.
3. Run the quality gate with python3 test_demo.py
4. Run the end to end demo with python3 run_demo.py

No credentials are committed to this repository. Environment variable names only.

## Benchmark

A three-task paired synthetic benchmark is documented in BENCHMARK.md with raw rows in results.csv. Full context and Meko both passed 3/3 quality gates. Median estimated context tokens among passing runs were 1270 for full context and 86 for Meko. Token counts are character based estimates, not model billing tokens.

## License

MIT
