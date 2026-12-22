# Signal Workforce integration starter kit

For automation agencies, AI builders and recruiting/business research teams. Start with free, limited public-source results, then choose a paid API for expanded data or prepaid deterministic utilities.

[Explore source-backed services](https://signalworkforce.patricknilles.com/data-services?utm_source=github&utm_medium=integration&utm_campaign=first100) | [Buy prepaid registry credits](https://signalworkforce.patricknilles.com/credits?utm_source=github&utm_medium=integration&utm_campaign=first100) | [API catalog](https://signalworkforce.patricknilles.com/catalog.json).

## Remote MCP and Postman

Use the public Streamable HTTP endpoint `https://signalworkforce.patricknilles.com/agent-mcp` to find tools and retrieve fixed examples. For custom runs, configure the `X-Signal-Access-Token` header privately in a trusted client and confirm one prepaid credit per logical operation. Never put tokens in tool arguments. See the [live integration guide](https://signalworkforce.patricknilles.com/integrations?utm_source=github&utm_medium=integration) and [MCP descriptor](../../server.json). [Postman collection](postman-collection.json) and [RapidAPI read-only import spec](rapidapi-free-openapi.json) contain free endpoints only; they are not marketplace listings yet. Do not enable a marketplace paid plan against these sample endpoints. No real paid call was used to verify the MCP integration.

## n8n (no custom nodes)

1. Download [n8n-free-previews.json](n8n-free-previews.json). In n8n, import JSON and manually run it. It retrieves limited SEC company data, public employer job postings, grant opportunities, domain records and a fixed cost-per-hire example. No account or payment required. Daily preview limits and upstream availability apply. Do not schedule recurring use of the free preview.
2. For a paid deterministic tool, create a credit account at the [credit page](https://signalworkforce.patricknilles.com/credits), securely save the recovery token and purchase credits if desired. The listed US price is $4.99 for 100 credits, before applicable taxes.
3. Import [n8n-prepaid-cost-per-hire.json](n8n-prepaid-cost-per-hire.json). Configure an n8n generic Header Auth credential with header name Authorization and value Bearer YOUR_TOKEN. Do not put the recovery token into shared workflow JSON. Set the Idempotency-Key header to a unique 16–100 character logical request ID, and reuse it for retrying exactly the same operation. Change it for a new operation. The example computes $1,000 / 2 hires = $500 per hire. Running this workflow consumes one existing credit on success. No automatic retry or scheduling is enabled.
4. Substitute other registry tool IDs and inputs from the catalog. Card credits cover the 92 registry tools only, not separately hosted data APIs.

Official n8n docs: [Import JSON](https://docs.n8n.io/workflows/export-import/) and [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/).

## Python / general HTTP integrations

Download [signal_client.py](signal_client.py), Python 3.9+ (standard library only).

```sh
python signal_client.py sample recruiting-cost-per-hire
python signal_client.py preview company '{"company":"AAPL"}'
python signal_client.py preview jobs '{"provider":"greenhouse","board":"stripe"}'
python signal_client.py preview grants '{"keyword":"small business","limit":3}'
python signal_client.py preview domain '{"domain":"example.com"}'
```

For paid registry calls, privately set SIGNAL_WORKFORCE_TOKEN from your credit account, then:

```sh
python signal_client.py balance
python signal_client.py run recruiting-cost-per-hire '{"cost":1000,"hires":2}' --request-id YOUR_UNIQUE_REQUEST_ID --consume-credit
```

Replace the example request ID with your unique logical operation ID. The second command consumes one prepaid credit. Reuse the same ID and identical request on uncertain failures; no automatic retry or payment initiation is implemented. Never disclose your token.

## Expanded public-source APIs (separate x402 payment)

| Use case | Service | Paid USDC per call |
|---|---|---:|
| Public-company research | CompanySignal | 0.05 |
| Public employer job listings | JobSignal | 0.02 |
| Federal grant discovery | GrantSignal | 0.02 |
| DNS/RDAP | DomainSignal | 0.01 |

See the [service contracts](../agent-data-apis.md) for POST endpoints. Use an authorized x402 v2 client only after reviewing the 402 challenge and confirming its network, resource, recipient and price. This kit intentionally does not sign or settle cryptocurrency transactions. A successful preview does not prove paid settlement. ProofRelay remains excluded.

## Partner pilot

Choose one workflow, run the free preview manually with non-sensitive public inputs, verify the source and output, and budget a small number of paid requests only after you approve the terms. Track successful paid requests, result quality, integration time and repeat usage. For integration feedback, open a GitHub issue on this repository if issues are enabled. No paid partnership or uptime guarantee is implied.
