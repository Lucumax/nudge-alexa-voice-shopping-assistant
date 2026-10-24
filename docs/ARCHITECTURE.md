# Architecture

Nudge is a local, standard-library Python application plus a static web page. This note is the short map; the README has the behavior in full.

## Components

| Part | File | Role |
|---|---|---|
| HTTP server | `app/server.py` | Loopback-only server. Serves the page, REST endpoints (`GET /api/state`, `POST /api/*`) and `/mcp`. Checks Host, Origin and fetch metadata, issues the two per-run tokens, adds the Content-Security-Policy. |
| MCP server | `app/mcp.py` | Streamable HTTP server for protocol revision 2025-11-25: sessions, 16 typed tools, JSON-RPC errors. Calls the same service methods as the REST routes. |
| Service | `app/service.py` | The product logic: autonomy tiers per category, proposals and read-backs, terms binding, step-up code, undo, daily check, earned autonomy, persistence and startup checks. |
| Language layer | `app/voice.py` | Rule-based parser for typed or spoken commands. Not a learned model. |
| Catalog and strings | `app/catalog.py`, `copy/strings.json`, `app/texts.py`, `app/svg.py` | Twelve sample products, interface strings, generated imagery. |
| Web client | `app/static/` | A genuine MCP client for actions; reads its display state from `GET /api/state`. |
| Core | `vendor/approval_receipt/` | The approval-receipt core, version 2.0.0, vendored unmodified: policy check, engine, mock payment adapter, signed hash-chained ledger and checkpoint. |
| Explainer | `explainer/` | Self-contained animated walkthrough, tested separately. |

## Data flow

```
 person (browser page)                         agent host (any MCP client)
   page token                                    host token (printed at startup)
        |                                               |
        | JSON-RPC over HTTP            JSON-RPC over HTTP
        v                                               v
   +----------------------- /mcp  (app/mcp.py) ---------------------+
   |  role comes from the token only: person or agent               |
   +--------------------------------+-------------------------------+
                                    | same service methods
   REST: GET /api/state, POST /api/* (page token only)
                                    |
                                    v
                         app/service.py
        propose -> read-back (proposal id + terms hash) -> yes
        -> step-up code if $100 or more -> approve -> complete
        undo (24 h) | report problem | reconcile unknown | daily check
                                    |
                                    v
                       vendor/approval_receipt
        check() ALLOW / ESCALATE / DENY -> engine -> MockAdapter
        every state change -> signed, hash-chained receipt + checkpoint
                                    |
                                    v
        .nudge-data/receipts.jsonl, saved state, checkpoint folder
```

How a purchase moves:

1. A person taps Review and buy, or an agent calls `propose_purchase`. The service prepares an order and returns a read-back with a proposal id. Nothing is bought.
2. Suggest and Ask first categories use a mandate with a per-payment limit of 0, so every order escalates in the core and waits for a human yes. Within limits categories use a second mandate with real limits; the service routes to it only when the core's pure `check()` returns ALLOW.
3. The yes must name the open proposal id. The service re-checks the stored terms (product, quantity, delivery, card last four, unit price, total) against the catalog before approving.
4. Orders of $100 or more need a 4-digit code that appears only on the simulated phone panel.
5. Each state change is a receipt. Verification recomputes the chain against a checkpoint kept in its own folder.

## Trust boundaries

- Person versus agent. Two bearer tokens, generated per run. The server derives the role from the token alone. The host token can propose, decline, undo, report a problem, pause, lower autonomy, run the daily check and verify. It cannot say yes, enter a code, confirm a raise in autonomy, accept an offer or resume after a pause.
- Browser versus server. Loopback binding only; exact Host and Origin checks; cross-site fetch metadata refused; page state requires the page token.
- Application versus core. The core's own approval digest covers store, amount, category and mandate. The application adds the binding to product, quantity and delivery through the terms hash.
- Receipts versus truth. The ledger detects edits against a trusted checkpoint. It does not prove a recorded fact was true. The checkpoint is on the same disk, so an attacker who can replace both is not detected.
- Everything outside the machine is simulated: store, payment, phone, identity and Alexa+ itself. The app makes no external requests (a test checks this).

## Persistence and recovery

State is local files for one process: receipts, saved state and a checkpoint. At startup the saved state is compared with the verified receipts; if they disagree, startup stops with a message and changes nothing. `--reset-demo` is the only way to delete data, and it is explicit.
