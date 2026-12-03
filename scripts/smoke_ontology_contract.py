#!/usr/bin/env python3
"""CoOps-owned ontology contract smoke (roadmap: dashboard-facing fields).

Does not touch peer repos. Default base URL: http://127.0.0.1:8003
"""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request

REQUIRED = {
    "domain",
    "today_validations",
    "pass_rate",
    "top_errors",
    "high_risk_contracts",
    "pending_approvals",
    "is_empty",
    "generated_at",
    "service",
}


def main() -> int:
    base = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8003").rstrip("/")
    url = f"{base}/api/v1/ontology/stats"
    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            code = resp.status
    except urllib.error.HTTPError as exc:
        print(f"FAIL http={exc.code} url={url}")
        return 1
    except Exception as exc:  # noqa: BLE001 — smoke exit
        print(f"FAIL error={exc} url={url}")
        return 1
    missing = sorted(REQUIRED - set(body))
    if code != 200 or missing:
        print(f"FAIL http={code} missing={missing}")
        return 1
    if body.get("domain") != "business" or body.get("service") != "coops":
        print(f"FAIL domain/service={body.get('domain')}/{body.get('service')}")
        return 1
    # invalid bearer must 401
    req = urllib.request.Request(
        url,
        headers={"Authorization": "Bearer not-a-jwt"},
    )
    try:
        urllib.request.urlopen(req, timeout=10)
        print("FAIL expected 401 for invalid bearer")
        return 1
    except urllib.error.HTTPError as exc:
        if exc.code != 401:
            print(f"FAIL invalid bearer http={exc.code}")
            return 1
    print(
        "OK",
        f"validations={body['today_validations']}",
        f"is_empty={body['is_empty']}",
        f"pass_rate={body['pass_rate']}",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
