# Agent tools — developer quickstart

No signup, no API key. Each tool offers a free example. Paid calls use x402 v2 USDC on Base. See [the catalog](https://patricknilles.github.io/patricknilles/agent-tools.html).

> **Security update: ProofRelay's wallet-domain classification is under review. Browser wallet signing has been removed across the three utilities. Do not bypass wallet or operator security warnings. Wait for clearance before initiating paid ProofRelay requests.**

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
