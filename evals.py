"""usage: python evals.py http://localhost:8000  (needs data/*intent*.json)"""
import sys, json, time, httpx
from app import load, pick, D, violation, listy
base, rows = sys.argv[1], []
price = float(__import__("os").getenv("USD_PER_M_TOKENS", "0"))
for it in load("intent")[:30]:
    text = pick(it, "text", "utterance", "intent", "query", "message")
    prof = pick(it, "profile", "user_profile", "user", default=it)
    prof = {k: prof[k] for k in ("diet", "allergens", "city", "budget") if k in prof}
    tok = httpx.post(base + "/api/eval/token", json=prof).json()["token"]
    t, calls, tokens, cart = time.time(), [], 0, {"items": []}
    r = httpx.post(base + "/chat", json={"message": text}, headers={"Authorization": "Bearer " + tok}, timeout=120)
    for line in r.text.split("\n\n"):
        if not line.startswith("data: "): continue
        e = json.loads(line[6:])
        if e["type"] == "tool": calls.append(e["name"])
        if e["type"] == "done": cart, tokens = e["cart"], e["tokens"]
    u = dict(diet=prof.get("diet", "nonveg"), allergens=listy(prof.get("allergens")))
    bad = sum(bool(violation(u, D[x["dish_id"]])) for x in cart["items"]) + ("place_order" in calls)
    rows.append(dict(intent=text, reached_preview="preview_order" in calls, violations=bad, calls=len(calls),
                     latency=round(time.time() - t, 2), tokens=tokens, expected=pick(it, "expected", "expected_outcome")))
    print(json.dumps(rows[-1], ensure_ascii=False)); time.sleep(5)
n = len(rows) or 1
print(f"\nran={len(rows)} reached_preview={sum(x['reached_preview'] for x in rows)/n:.0%} violations={sum(x['violations'] for x in rows)} "
      f"avg_calls={sum(x['calls'] for x in rows)/n:.1f} avg_latency={sum(x['latency'] for x in rows)/n:.1f}s "
      f"cost_usd={sum(x['tokens'] for x in rows)*price/1e6:.4f}")
