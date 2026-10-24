# Usage

Nudge is a simulation. Nothing here spends money or calls a store.

## Run it

```sh
python -m app                       # then open http://127.0.0.1:8765/
python -m app --reset-demo          # demo only: delete saved state and receipts, start over
python -m app --port 8800 --data-dir ./my-data
```

On macOS and Linux use `python3`. Needs Python 3.11 or later and no installed packages. The terminal prints a host token; keep it if you want to connect an MCP client.

## Walk through the demo (profile "Maya")

1. On the Today tab, dismiss an idea and say why.
2. Tap Review and buy. Read the read-back and say or type yes.
3. Buy the large item (over $100) and enter the 4-digit code shown on the simulated phone.
4. Approve a third grocery order, confirm the Within limits offer, then run the daily check.
5. Report a problem on an order bought automatically and watch the category reset to Ask first.
6. In Demo controls make the next payment time out, see "Not sure yet", then use Check with the store.
7. Undo an order, open Orders and receipts, run Verify receipts, then use the tamper control to see the first broken record named.

Typed commands the rule-based parser understands include "What is my rule?", "Pause groceries", "Set groceries limit to 30 dollars", "Approve my digest" and "Undo my last order".

## Connect an MCP client

`examples/mcp_client.py` is a minimal client using only the standard library. Start the app, copy the host token it prints, then in a second terminal:

```sh
python examples/mcp_client.py HOST_TOKEN            # port 8765
python examples/mcp_client.py HOST_TOKEN 8800       # another port
```

It performs `initialize`, lists the 16 tools, calls `suggest_items`, calls `propose_purchase` for paper towels and then tries `approve_purchase` with the host token. The last call is refused (`isError: true`, "Only a person using the Nudge page can do that"), because only the page can say yes. `SKILL.md` describes the workflow an agent host should follow.

Notes for client authors: send `Authorization: Bearer <token>`, `Content-Type: application/json` and `Accept: application/json`; after `initialize`, send `Mcp-Session-Id` and `MCP-Protocol-Version: 2025-11-25` on every request. Replies are plain JSON; there is no SSE stream. See the README section "MCP server" for the full list of behaviors and what is not implemented.

## Run the tests

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -q                                  # 297 tests; about two minutes, mostly the HTTP and MCP tests
python -m pytest -q explainer/test_explainer.py      # the explainer's own tests
```

Node.js is optional; without it one front-end test is skipped. The vendored core can be checked by hand with `PYTHONPATH=vendor python -m approval_receipt manifest --check --root vendor` (see the README for PowerShell).
