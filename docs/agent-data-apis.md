# Signal Workforce: five source-backed APIs for people and AI agents

[Explore source-backed APIs and free previews](https://signal-workforce.goofybrine64.chatgpt.site/data-services?utm_source=github&utm_medium=referral). These services retrieve public-source data or inspect payment requirements; they are separate from the 92 credit-funded registry utilities.

Live limited previews are free. Full API requests are priced per call in USDC on Base with x402 v2. No API keys or browser wallet connection. Use an authorized client and independently inspect payment terms before signing. Paid settlement has not yet been independently confirmed.

## GrantSignal — $0.02/call

US federal grant opportunities from Grants.gov.

- [Live preview](https://grantsignal-data-api.goofybrine64.chatgpt.site)
- [OpenAPI](https://grantsignal-data-api.goofybrine64.chatgpt.site/openapi.json)
- [Agent guide](https://grantsignal-data-api.goofybrine64.chatgpt.site/llms.txt)
- [Discovery manifest](https://grantsignal-data-api.goofybrine64.chatgpt.site/.well-known/x402)
- `POST https://grantsignal-data-api.goofybrine64.chatgpt.site/api/grants`
- Example request: `{"keyword":"small business","limit":20}`

## DomainSignal — $0.01/call

RDAP registration evidence and DNS records.

- [Live preview](https://domainsignal-data-api.goofybrine64.chatgpt.site)
- [OpenAPI](https://domainsignal-data-api.goofybrine64.chatgpt.site/openapi.json)
- [Agent guide](https://domainsignal-data-api.goofybrine64.chatgpt.site/llms.txt)
- [Discovery manifest](https://domainsignal-data-api.goofybrine64.chatgpt.site/.well-known/x402)
- `POST https://domainsignal-data-api.goofybrine64.chatgpt.site/api/domain`
- Example request: `{"domain":"example.com"}`

## CompanySignal — $0.05/call

SEC public-company profiles, filings and available employee facts.

- [Live preview](https://companysignal-data-api.goofybrine64.chatgpt.site)
- [OpenAPI](https://companysignal-data-api.goofybrine64.chatgpt.site/openapi.json)
- [Agent guide](https://companysignal-data-api.goofybrine64.chatgpt.site/llms.txt)
- [Discovery manifest](https://companysignal-data-api.goofybrine64.chatgpt.site/.well-known/x402)
- `POST https://companysignal-data-api.goofybrine64.chatgpt.site/api/company`
- Example request: `{"company":"AAPL"}`

## AgentTrust — $0.02/call

Unsigned x402 GET payment challenge inspection, not a security rating.

- [Live preview](https://agenttrust-data-api.goofybrine64.chatgpt.site)
- [OpenAPI](https://agenttrust-data-api.goofybrine64.chatgpt.site/openapi.json)
- [Agent guide](https://agenttrust-data-api.goofybrine64.chatgpt.site/llms.txt)
- [Discovery manifest](https://agenttrust-data-api.goofybrine64.chatgpt.site/.well-known/x402)
- `POST https://agenttrust-data-api.goofybrine64.chatgpt.site/api/check`
- Example request: `{"url":"https://api.nohumans.directory/v1/demand/report"}`

## JobSignal — $0.02/call

Current public Greenhouse and Lever listings by employer board.

- [Live preview](https://jobsignal-data-api.goofybrine64.chatgpt.site)
- [OpenAPI](https://jobsignal-data-api.goofybrine64.chatgpt.site/openapi.json)
- [Agent guide](https://jobsignal-data-api.goofybrine64.chatgpt.site/llms.txt)
- [Discovery manifest](https://jobsignal-data-api.goofybrine64.chatgpt.site/.well-known/x402)
- `POST https://jobsignal-data-api.goofybrine64.chatgpt.site/api/jobs`
- Example request: `{"provider":"greenhouse","board":"stripe"}`

Source availability varies. No guarantee of successful payment or third-party data accuracy; never bypass a security warning.


**Integration starter kit:** [n8n workflows and Python client](signal-integrations/README.md) for free source-data previews and prepaid registry calls.
