#!/usr/bin/env python3
"""Repeated direct + gateway health/ontology checks; optional controlled restart.

Usage:
  python scripts/verify_ops_stability.py [--rounds 20] [--restart]
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import time
import urllib.error
import urllib.request


def _code(url: str, headers: dict[str, str] | None = None) -> int:
    req = urllib.request.Request(url, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            return int(resp.status)
    except urllib.error.HTTPError as exc:
        return int(exc.code)
    except Exception:  # noqa: BLE001
        return 0


def _wait_healthy(url: str, timeout_s: float = 60.0) -> bool:
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        if _code(url) == 200:
            return True
        time.sleep(2)
    return False


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--rounds", type=int, default=20)
    p.add_argument("--restart", action="store_true")
    p.add_argument("--direct", default="http://127.0.0.1:8003")
    p.add_argument("--gateway", default="http://127.0.0.1:8090")
    args = p.parse_args()

    direct = args.direct.rstrip("/")
    gw = args.gateway.rstrip("/")
    ok = fail = 0
    for i in range(1, args.rounds + 1):
        h = _code(f"{direct}/health")
        o = _code(f"{direct}/api/v1/ontology/stats")
        g = _code(f"{gw}/api/ops/health")
        go = _code(f"{gw}/api/ops/api/v1/ontology/stats")
        bad = _code(
            f"{direct}/api/v1/ontology/stats",
            headers={"Authorization": "Bearer not-a-jwt"},
        )
        if h == 200 and o == 200 and g == 200 and go == 200 and bad == 401:
            ok += 1
        else:
            fail += 1
            print(f"FAIL iter={i} health={h} ont={o} gw={g} gw_ont={go} bad401={bad}")
    print(f"REPEAT ok={ok} fail={fail} rounds={args.rounds}")

    if args.restart:
        print("RESTART coops-api-dev ...")
        subprocess.run(["docker", "restart", "coops-api-dev"], check=False)
        if not _wait_healthy(f"{direct}/health"):
            print("FAIL restart_health_timeout")
            return 1
        h = _code(f"{direct}/health")
        o = _code(f"{direct}/api/v1/ontology/stats")
        g = _code(f"{gw}/api/ops/health")
        print(f"POST_RESTART health={h} ont={o} gw_ops={g}")
        if h != 200 or o != 200:
            return 1
    return 0 if fail == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
