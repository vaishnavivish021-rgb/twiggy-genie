# Architecture
    Web UI -> /chat (agent loop) -> tool functions <- /mcp <- Claude / Cursor / Inspector
                                        |
                     dataset (memory) + SQLite (users, carts, orders, confirmations)

Data model (key-value in SQLite): user, email, tok (hashed), cart, order, conf, hist, pending.

## Trade-offs
- Agent calls the same functions as MCP in-process (not over HTTP): less latency, one set of guardrails.
- MCP is a hand-written stateless JSON-RPC subset: small, no sessions or server push.
- Restaurant descriptions are never returned by tools, so injected text cannot reach the model.
- Confirmation id: server-side, 5 min, single use, tied to cart contents.
- ETA: prep + straight-line km at 20 km/h from the city centre.
- Order status advances one step per minute.
- SQLite is lost on redeploy if the host disk is temporary.
