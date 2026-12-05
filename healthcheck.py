#!/usr/bin/env python3
"""Dependency-free endpoint health probe.

Checks an HTTP(S) endpoint for an expected status code and, optionally,
expected body text. Prints a one-line result (or JSON with --json) and
exits 0 on success, 1 on failure, so it drops straight into cron, CI,
or a monitoring loop.

Examples:
    ./healthcheck.py https://example.com/health
    ./healthcheck.py https://example.com/generate_204 --expect-status 204
    ./healthcheck.py https://example.com --expect-text "ok" --json
"""

import argparse
import json
import sys
import time
import urllib.error
import urllib.request


def probe(url: str, timeout: float, expect_text: str | None) -> dict:
    """Run one probe and return a result dict."""
    request = urllib.request.Request(url, headers={"User-Agent": "healthcheck/1.0"})
    started = time.monotonic()
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read().decode("utf-8", errors="replace")
            status = response.status
    except urllib.error.HTTPError as err:
        body = err.read().decode("utf-8", errors="replace")
        status = err.code
    except (urllib.error.URLError, TimeoutError, OSError) as err:
        return {
            "url": url,
            "ok": False,
            "status": None,
            "latency_s": round(time.monotonic() - started, 3),
            "error": str(err),
        }
    latency = round(time.monotonic() - started, 3)
    result = {"url": url, "status": status, "latency_s": latency, "error": None}
    if expect_text is not None:
        result["text_found"] = expect_text in body
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("url", help="endpoint to probe")
    parser.add_argument("--expect-status", type=int, default=200,
                        help="expected HTTP status (default: 200)")
    parser.add_argument("--expect-text", default=None,
                        help="substring that must appear in the response body")
    parser.add_argument("--timeout", type=float, default=10.0,
                        help="request timeout in seconds (default: 10)")
    parser.add_argument("--json", action="store_true", help="emit JSON")
    args = parser.parse_args()

    result = probe(args.url, args.timeout, args.expect_text)
    ok = result.get("status") == args.expect_status
    if args.expect_text is not None:
        ok = ok and bool(result.get("text_found"))
    result["ok"] = ok

    if args.json:
        print(json.dumps(result))
    elif ok:
        print(f"OK {args.url} status={result['status']} latency={result['latency_s']}s")
    else:
        detail = result.get('error') or f"status={result.get('status')}"
        print(f"FAIL {args.url} {detail} latency={result['latency_s']}s")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
