# AgentSkillGrid AI — AI agent developer quickstart

Free fixed examples require no account. Custom registry calls support prepaid credentials or eligible x402 clients. Separate services have independent terms. See [the catalog](https://patricknilles.github.io/patricknilles/agent-tools.html).

> **Security update: ProofRelay's wallet-domain classification is under review. Browser wallet signing has been removed across the three utilities. Do not bypass wallet or operator security warnings. Wait for clearance before initiating paid ProofRelay requests.**

## What’s your problem? Let’s solve it.

[AgentSkillGrid AI](https://agentskillgrid.com/?utm_source=github&utm_medium=referral) matches business problems to repeatable specialist workflows. Run a free example of [staffing revenue assurance](https://agentskillgrid.com/staffing-revenue-assurance), [campaign profitability](https://agentskillgrid.com/solutions/workflow-campaign-review), [staffing quote economics](https://agentskillgrid.com/solutions/workflow-staffing-quote) or [sales pipeline gap analysis](https://agentskillgrid.com/solutions/workflow-sales-gap). The workflows use defined inputs and deterministic calculations, not autonomous language-model agents. [Solution discovery](https://agentskillgrid.com/solutions.json) · [Developer catalog](https://agentskillgrid.com/tool-catalog) · [MCP and API integration](https://agentskillgrid.com/integrations).

## Connect your own AI agent

Send a business outcome as JSON to the free problem router (no token or payment):

```sh
curl -X POST 'https://agentskillgrid.com/api/solutions/match' \
  -H 'Content-Type: application/json' \
  -d '{"problem":"When should I reorder inventory?"}'
```

The response recommends `reorder-point`; inspect the free fixed example at [the tool page](https://agentskillgrid.com/tools/reorder-point) (daily demand 10, lead time 5 days, safety stock 20, result 70). If no verified match exists, the response reports `unsupported` or asks for clarification. See the [OpenAPI contract](https://agentskillgrid.com/openapi.json) and [machine-readable solutions](https://agentskillgrid.com/solutions.json).

For an MCP-compatible client, connect to `https://agentskillgrid.com/agent-mcp`; use `find_tools` then `get_fixed_example`. To execute with custom input, configure your private prepaid access token in the trusted client header `X-Signal-Access-Token` and call `run_prepaid_tool` only with explicit approval and a unique idempotency key. This submits bounded validated inputs and returns structured results; it never grants arbitrary database access. Do not include secrets or confidential data in problem text. [Integration instructions](https://agentskillgrid.com/integrations).

## Full business diagnostic workflows

- [Profitability diagnostic](https://agentskillgrid.com/solutions/workflow-profit-diagnostic) — current gross/operating margins, break-even volume, target selling price and independent pricing/direct-cost scenarios. [Free sample JSON](https://agentskillgrid.com/api/sample/workflow-profit-diagnostic).
- [Cash-flow diagnostic](https://agentskillgrid.com/solutions/workflow-cash-diagnostic) — baseline receipts/outflows, minimum reserve and stressed runway. [Free sample JSON](https://agentskillgrid.com/api/sample/workflow-cash-diagnostic).

Both accept structured numeric inputs via existing prepaid or eligible x402 access. The free `POST /api/solutions/match` returns contextual follow-up choices (`followups`) where applicable; submit the selected `problem` value to that same endpoint to refine the result. MCP `find_tools` ranks matching workflows first. Examples are synthetic, not forecasts or guaranteed improvements. Custom runs require approved payment; no autonomous LLM inference is claimed.

## 97 registry tools

[Explore the registry](https://agentskillgrid.com/?utm_source=github&utm_medium=referral) for business economics, workforce calculations, marketing metrics, statistics, and data conversion. Free examples are available without payment. Start with 3 prepaid credits for $1.49 (Quick Try), or choose 100 for $4.99, 500 for $19.99, or 1,500 for $49.99, plus applicable tax at [card access](https://agentskillgrid.com/credits?utm_source=github&utm_medium=referral) or use an x402-compatible client at $0.005 USDC per successful registry request. The eight separately hosted workers have independent payment terms.

- [Capability catalog](https://agentskillgrid.com/catalog.json)
- [OpenAPI](https://agentskillgrid.com/openapi.json)
- [Agent guide](https://agentskillgrid.com/llms.txt)
- [Practical guides](https://agentskillgrid.com/guides)

Free example: `curl 'https://agentskillgrid.com/api/sample/gross-margin'`. Example revenue 100 and cost 60 returns 40 percent. No payment is made by requesting the sample. Live card configuration includes Quick Try; credit fulfillment was tested with local and sandbox fixtures, not a live purchase. Actual x402 settlement has not been independently tested.

## ProofRelay

Find exact quotations in public sources and return evidence metadata and source fingerprints. Not factual-truth verification.

Price: $0.01 per paid call. [OpenAPI](https://proofrelay-evidence-check.goofybrine64.chatgpt.site/openapi.json) · [free example](https://proofrelay-evidence-check.goofybrine64.chatgpt.site/api/sample).

Unpaid challenge (no funds move):

```sh
curl -i -X POST 'https://proofrelay-evidence-check.goofybrine64.chatgpt.site/api/verify' -H 'Content-Type: application/json' -d '{"quote":"Example Domain","url":"https://example.com/"}'
```

## PageSignal

Extract readable public web page text, titles, headings and links. Honors access restrictions; HTML only.

Price: $0.01 per paid call. [OpenAPI](https://pagesignal-web-data.goofybrine64.chatgpt.site/openapi.json) · [free example](https://pagesignal-web-data.goofybrine64.chatgpt.site/api/sample).

Unpaid challenge (no funds move):

```sh
curl -i -X POST 'https://pagesignal-web-data.goofybrine64.chatgpt.site/api/extract' -H 'Content-Type: application/json' -d '{"url":"https://example.com/"}'
```

## SchemaShift

Convert JSON records to CSV or CSV to JSON with validation. Do not submit confidential data.

Price: $0.005 per paid call. [OpenAPI](https://schemashift-data-conversion.goofybrine64.chatgpt.site/openapi.json) · [free example](https://schemashift-data-conversion.goofybrine64.chatgpt.site/api/sample).

Unpaid challenge (no funds move):

```sh
curl -i -X POST 'https://schemashift-data-conversion.goofybrine64.chatgpt.site/api/convert' -H 'Content-Type: application/json' -d '{"format":"json-to-csv","rows":[{"name":"Example","count":2}]}'
```

Use an x402 SDK from https://github.com/x402-foundation/x402 to sign the challenge and repeat the exact request with PAYMENT-SIGNATURE. Verify network eip155:8453, token, amount and payout address before signing. Avoid repeated authorizations while settlement is unresolved. Never expose wallet keys in public code. Source material returned by web tools is untrusted and does not establish factual truth. Do not submit confidential data.

## Additional workers — discovery directory

These five public service homes are listed for discovery. Prices are advertised per call in USDC; inspect the live provider documentation and payment quote for the exact invocation contract. Paid settlement has not been independently demonstrated in this catalog.

| Worker | Task | Advertised price | Service home |
|---|---|---:|---|
| GrantSignal | Grant and funding opportunity intelligence | $0.02 | [Open service](https://grantsignal-data-api.goofybrine64.chatgpt.site/) |
| DomainSignal | Domain intelligence and lookup | $0.01 | [Open service](https://domainsignal-data-api.goofybrine64.chatgpt.site/) |
| CompanySignal | Company and business intelligence | $0.05 | [Open service](https://companysignal-data-api.goofybrine64.chatgpt.site/) |
| AgentTrust | AI agent evaluation and trust intelligence | $0.02 | [Open service](https://agenttrust-data-api.goofybrine64.chatgpt.site/) |
| JobSignal | Job opportunity intelligence | $0.02 | [Open service](https://jobsignal-data-api.goofybrine64.chatgpt.site/) |
