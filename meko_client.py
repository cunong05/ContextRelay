"""Minimal Meko MCP client for ContextRelay.

Reads MEKO_API_KEY and MEKO_DATAPACK_ID from the environment. The key
is sent as a bearer token to the Meko MCP endpoint and never logged.
Judges run this with their own free Meko account.
"""

import json
import os
import urllib.request

ENDPOINT = os.environ.get("MEKO_MCP_ENDPOINT", "https://mcp.mekodata.ai/mcp")


class MekoClient:
    def __init__(self, api_key: str, datapack_id: str):
        self.api_key = api_key
        self.datapack_id = datapack_id
        self.session = None
        self.sequence = 0

    @classmethod
    def from_env(cls) -> "MekoClient":
        return cls(os.environ["MEKO_API_KEY"], os.environ["MEKO_DATAPACK_ID"])

    def _send(self, method: str, params: dict, notification: bool = False):
        self.sequence += 1
        body = {"jsonrpc": "2.0", "method": method, "params": params}
        if not notification:
            body["id"] = self.sequence
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "Authorization": f"Bearer {self.api_key}",
        }
        if self.session:
            headers["Mcp-Session-Id"] = self.session
        request = urllib.request.Request(
            ENDPOINT, data=json.dumps(body).encode(), headers=headers, method="POST"
        )
        with urllib.request.urlopen(request, timeout=45) as response:
            if session := response.headers.get("Mcp-Session-Id"):
                self.session = session
            if notification:
                return None
            payload = response.read().decode()
        for line in payload.splitlines():
            if line.startswith("data:"):
                return json.loads(line[5:])["result"]
        return json.loads(payload)["result"]

    def connect(self) -> None:
        self._send(
            "initialize",
            {
                "protocolVersion": "2025-06-18",
                "capabilities": {},
                "clientInfo": {"name": "contextrelay", "version": "0.1.0"},
            },
        )
        self._send("notifications/initialized", {}, notification=True)

    def call(self, tool: str, arguments: dict) -> dict:
        arguments.setdefault("datapack_id", self.datapack_id)
        result = self._send("tools/call", {"name": tool, "arguments": arguments})
        text = result["content"][0]["text"]
        return json.loads(text)
