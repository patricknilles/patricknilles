"""Signal Workforce starter client (Python 3.9+, standard library only)."""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request

REGISTRY = "https://signal-workforce.goofybrine64.chatgpt.site"
SERVICES = {
    "company": "https://companysignal-data-api.goofybrine64.chatgpt.site",
    "jobs": "https://jobsignal-data-api.goofybrine64.chatgpt.site",
    "grants": "https://grantsignal-data-api.goofybrine64.chatgpt.site",
    "domain": "https://domainsignal-data-api.goofybrine64.chatgpt.site",
}

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def request(path, *, method="GET", body=None, token=None, key=None, origin=REGISTRY):
    if origin not in (REGISTRY, *SERVICES.values()):
        raise ValueError("Unrecognized service origin")
    headers = {"Accept": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    if key:
        headers["Idempotency-Key"] = key
    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode()
    req = urllib.request.Request(origin + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as res:
            return json.load(res)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code}; no automatic retry. Check the service and reuse the same request ID for a credit retry.") from None

def tool_id(value):
    if not re.fullmatch(r"[a-z0-9-]+", value):
        raise ValueError("Invalid tool ID")
    return value

def main():
    p = argparse.ArgumentParser(description=__doc__)
    subs = p.add_subparsers(dest="command", required=True)
    s = subs.add_parser("sample", help="Free fixed registry example")
    s.add_argument("tool")
    s = subs.add_parser("source-sample", help="Free source-backed example")
    s.add_argument("service", choices=SERVICES)
    s = subs.add_parser("preview", help="Limited public-source preview; daily caps apply")
    s.add_argument("service", choices=SERVICES)
    s.add_argument("input_json")
    subs.add_parser("balance", help="Read credit balance")
    s = subs.add_parser("run", help="Consume one existing prepaid credit")
    s.add_argument("tool")
    s.add_argument("input_json")
    s.add_argument("--request-id", required=True)
    s.add_argument("--consume-credit", action="store_true", required=True)
    a = p.parse_args()
    if a.command == "sample":
        result = request("/api/sample/" + tool_id(a.tool))
    elif a.command == "source-sample":
        result = request("/api/sample", origin=SERVICES[a.service])
    elif a.command == "preview":
        body = json.loads(a.input_json)
        if not isinstance(body, dict):
            raise ValueError("JSON input must be an object")
        result = request("/api/preview", method="POST", body=body, origin=SERVICES[a.service])
    else:
        token = os.environ.get("SIGNAL_WORKFORCE_TOKEN")
        if not token:
            raise ValueError("Set SIGNAL_WORKFORCE_TOKEN privately first")
        if a.command == "balance":
            result = request("/api/card/balance", token=token)
        else:
            if not re.fullmatch(r"[-a-zA-Z0-9_]{16,100}", a.request_id):
                raise ValueError("Request ID must be 16–100 letters, digits, underscores or hyphens")
            body = json.loads(a.input_json)
            if not isinstance(body, dict):
                raise ValueError("JSON input must be an object")
            result = request("/api/card/run/" + tool_id(a.tool), method="POST", body=body, token=token, key=a.request_id)
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, RuntimeError, OSError) as err:
        print(str(err), file=sys.stderr)
        sys.exit(1)
