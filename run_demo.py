"""End to end ContextRelay demo flow.

Agent A records the lesson, a human promotes it, Agent B retrieves it
from shared knowledge and applies the fix, Agent C reads the trace
inputs. Requires MEKO_API_KEY and MEKO_DATAPACK_ID in the environment.
Synthetic demo data only.
"""

import json
import time

from demo import LESSON, fixed_key, run_scenario
from meko_client import MekoClient


def main() -> None:
    client = MekoClient.from_env()
    client.connect()
    started = time.time()

    conversation = client.call(
        "conversation_create",
        {
            "agent_id": "contextrelay:agent-a",
            "session_id": f"contextrelay-demo-{int(started)}",
            "title": "ContextRelay demo run",
        },
    )
    conversation_id = conversation["id"]

    added = client.call(
        "memory_add",
        {
            "text": LESSON,
            "conversation_id": conversation_id,
            "agent_id": "contextrelay:agent-a",
        },
    )
    memory_id = added["results"][0]["id"]

    promoted = client.call(
        "memory_promote",
        {
            "conversation_id": conversation_id,
            "memory_ids": [memory_id],
            "agent_id": "contextrelay:agent-a",
        },
    )

    found = client.call(
        "knowledgebase_search",
        {
            "query": "duplicate payment idempotency key rule",
            "conversation_id": conversation_id,
            "limit": 5,
        },
    )
    lesson_found = bool(found.get("results"))

    result = run_scenario(fixed_key)
    print(
        json.dumps(
            {
                "conversation_id": conversation_id,
                "memory_id": memory_id,
                "promoted": promoted.get("inserted_ids", []),
                "lesson_retrieved_by_agent_b": lesson_found,
                "quality": result,
                "wall_seconds": round(time.time() - started, 2),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
