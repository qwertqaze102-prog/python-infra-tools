#!/usr/bin/env python3
import argparse
import sys
import time
import urllib.error
import urllib.request


def check(url: str, timeout: float) -> tuple[bool, str]:
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            return True, f"HTTP {resp.status}"
    except Exception as e:
        return False, str(e)


def main():
    p = argparse.ArgumentParser(description="HTTP health checker")
    p.add_argument("url")
    p.add_argument("--retries", type=int, default=3)
    p.add_argument("--timeout", type=float, default=5.0)
    p.add_argument("--sleep", type=float, default=1.0)
    args = p.parse_args()

    for i in range(1, args.retries + 1):
        ok, msg = check(args.url, args.timeout)
        print(f"try {i}/{args.retries}: {msg}")
        if ok:
            sys.exit(0)
        time.sleep(args.sleep)
    sys.exit(1)


if __name__ == "__main__":
    main()
