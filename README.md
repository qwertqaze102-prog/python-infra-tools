# Python Infra Tools

Small Python utilities for ops work:
- HTTP health checker with retries
- inventory CSV → JSON converter
- certificate expiry check

```bash
python tools/healthcheck.py https://example.com
python tools/cert_expiry.py example.com:443
python tools/inventory_convert.py samples/hosts.csv
```
