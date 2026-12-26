"""Minimal Python example calling Far Out's zero-auth Streamable HTTP MCP server & REST API."""
import json
import urllib.request

MCP_URL = "https://farout.now/api/mcp"

def call_mcp(method, params=None, req_id=1):
    payload = {"jsonrpc": "2.0", "id": req_id, "method": method, "params": params or {}}
    req = urllib.request.Request(
        MCP_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "Accept": "application/json, text/event-stream"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8")

if __name__ == "__main__":
    print(call_mcp("tools/list"))
