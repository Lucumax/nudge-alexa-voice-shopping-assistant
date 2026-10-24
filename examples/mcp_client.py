"""Minimal MCP client for the local Nudge server (standard library only).

Usage:  python examples/mcp_client.py HOST_TOKEN [PORT]
"""
import json
import sys
import urllib.request

token = sys.argv[1]
port = sys.argv[2] if len(sys.argv) > 2 else "8765"
URL = f"http://127.0.0.1:{port}/mcp"
VERSION = "2025-11-25"
session = None


def rpc(method, params=None, id=None):
    body = {"jsonrpc": "2.0", "method": method}
    if params is not None:
        body["params"] = params
    if id is not None:
        body["id"] = id
    headers = {"Content-Type": "application/json", "Accept": "application/json",
               "Authorization": f"Bearer {token}"}
    if session:
        headers["Mcp-Session-Id"] = session
        headers["MCP-Protocol-Version"] = VERSION
    req = urllib.request.Request(URL, json.dumps(body).encode(), headers)
    with urllib.request.urlopen(req) as r:
        text = r.read().decode()
        return r.headers.get("Mcp-Session-Id"), (json.loads(text) if text.strip() else None)


sid, init = rpc("initialize", {"protocolVersion": VERSION, "capabilities": {},
                               "clientInfo": {"name": "example-client", "version": "0.1"}}, id=1)
session = sid
rpc("notifications/initialized")
_, tools = rpc("tools/list", {}, id=2)
print("tools:", ", ".join(t["name"] for t in tools["result"]["tools"]))
_, ideas = rpc("tools/call", {"name": "suggest_items", "arguments": {}}, id=3)
cards = ideas["result"]["structuredContent"]["cards"]
print(f"{len(cards)} ideas, first:", cards[0]["product"]["name"], "-", cards[0]["reason"][:70])

# A host can prepare a purchase but cannot say yes to it.
_, prop = rpc("tools/call", {"name": "propose_purchase", "arguments": {"product_id": "paper-towels"}}, id=4)
print("read-back:", prop["result"]["content"][0]["text"][:200])
pid = prop["result"]["structuredContent"]["proposal_id"]
_, yes = rpc("tools/call", {"name": "approve_purchase", "arguments": {"proposal_id": pid, "confirm": True}}, id=5)
print("host tries to approve -> isError:", yes["result"].get("isError"), "|", yes["result"]["content"][0]["text"][:120])
