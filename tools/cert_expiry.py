#!/usr/bin/env python3
import argparse
import socket
import ssl
from datetime import datetime, timezone


def main():
    p = argparse.ArgumentParser(description="TLS certificate expiry check")
    p.add_argument("hostport", help="host:port")
    args = p.parse_args()
    host, port_s = args.hostport.split(":")
    port = int(port_s)

    ctx = ssl.create_default_context()
    with socket.create_connection((host, port), timeout=5) as sock:
        with ctx.wrap_socket(sock, server_hostname=host) as ssock:
            cert = ssock.getpeercert()
    not_after = cert.get("notAfter")
    # example: Jun 15 12:00:00 2027 GMT
    exp = datetime.strptime(not_after, "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
    days = (exp - datetime.now(timezone.utc)).days
    print(f"host={host} expires={exp.isoformat()} days_left={days}")
    raise SystemExit(0 if days > 14 else 2)


if __name__ == "__main__":
    main()
