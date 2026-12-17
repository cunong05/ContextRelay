# ContextRelay demo video

Target length: 2 minutes 45 seconds. Language: English. Keep the synthetic data label visible whenever the payment scenario is on screen.

## Storyboard and narration

### 0:00 to 0:20. The problem

Visual: ContextRelay storytelling page. Headline, The second shift starts smarter. Flow pills appear: Agent A learns, Human promotes, Agent B reuses.

Narration:
"Every coding agent starts with a clean slate. Yesterday's fix becomes today's repeated investigation. ContextRelay gives the whole team one governed project memory through Meko, so the second shift starts smarter."

On screen: One memory. Every coding agent.

### 0:20 to 0:50. Shift one

Visual: Shift one card, then the quality gate run without shared memory. Charges change to 2 and quality changes to FAIL.

Narration:
"In our synthetic payment scenario, Agent A finds a duplicate charge. The idempotency key was generated for every attempt, so a retry looked like a new payment. One order was charged twice, and the quality gate failed."

On screen: Synthetic demo data. 2 charges. FAIL.

### 0:50 to 1:20. The handover

Visual: The handover card. Decision trace lines for memory_add and promote appear one by one.

Narration:
"Agent A records the root cause, the rule, and the test evidence in Meko. A human reviews that lesson and promotes it into shared knowledge. Private memory does not silently become team truth. Promotion is explicit, governed, and traceable."

On screen: memory_add. Human promotion. Shared knowledge.

### 1:20 to 1:55. Shift two

Visual: Shift two card. Run with ContextRelay. Trace shows recall rerank 0.9998, charges change to 1, quality changes to PASS.

Narration:
"Agent B starts in a fresh session with no local history. Before coding, it retrieves the promoted lesson from Meko. The rule is simple: derive the idempotency key from the order id. The webhook retry collapses into the original payment, and the quality gate passes with one charge."

On screen: Fresh session. Recall first. 1 charge. PASS.

### 1:55 to 2:25. Benchmark

Visual: Three benchmark cards. No shared memory 0/3, full context 3/3 with 1270, Meko 3/3 with 86.

Narration:
"We ran three synthetic variants under three conditions. Without shared memory, none passed. Full context and Meko both passed all three. The median estimated context was 1270 tokens for full context and 86 for Meko, about 93 percent fewer at equal quality in this small benchmark."

On screen: Three-task synthetic benchmark. Token counts are character based estimates.

### 2:25 to 2:45. Close

Visual: Repository page, setup commands, then return to the storytelling headline.

Narration:
"ContextRelay uses Meko conversations, memory, learning, knowledge, artifacts, and decision tracing as one shared layer for coding agents. The code is open source, the demo is reproducible with a free Meko account, and every lesson keeps its provenance. One memory, every coding agent."

On screen: github.com/cunong05/ContextRelay

## Recording checklist

- Record at 1920 by 1080 when possible.
- Keep narration and captions in English.
- Keep the synthetic data label visible during the payment scenario.
- Show the FAIL run before the PASS run.
- Show the benchmark limits on screen.
- End on the repository URL for at least three seconds.
