# Twiggy Genie
Food ordering over MCP + a web agent.

## Setup
Unzip the dataset into `data/`, then:
    pip install -r requirements.txt
    export LLM_API_KEY=...
    uvicorn app:app
Check `/health` shows 120 restaurants and 3000 dishes.

## Test token / MCP
    curl -X POST URL/api/eval/token -d '{"diet":"veg","allergens":["peanuts"],"city":"Bengaluru","budget":500}'
MCP Inspector: Streamable HTTP, `URL/mcp`, header `Authorization: Bearer <token>`.

## Test login
Create one with "Sign up" on the home page.

## Feature status
M1-M5 implemented. M6: script `python evals.py URL`. G1: tool trace (replies arrive per step, not per token).
Not built: G2, G3, bonus features. Dataset field names are mapped by aliases in app.py.

## Eval results
Not run yet.

## AI usage log
Claude generated the initial code, tests and docs. (Add your own changes here.)
