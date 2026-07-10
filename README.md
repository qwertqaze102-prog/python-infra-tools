# Python Infra Tools

**Stack skills:** `Python · Linux · Git`

> Full portfolio stack: Linux · Docker · Kubernetes · Jenkins · GitLab CI · Ansible · Terraform · Prometheus · Grafana · Zabbix · Nginx · Git · Python · Bash · PowerShell
>
> Hub: https://github.com/qwertqaze102-prog/devops-portfolio-hub


## Toolkit map

```text
tools/
  healthcheck.py       → HTTP checks with retries
  cert_expiry.py       → TLS days left
  inventory_convert.py → CSV → JSON inventory
```

Small Python utilities for ops work:
- HTTP health checker with retries
- inventory CSV → JSON converter
- certificate expiry check

```bash
python tools/healthcheck.py https://example.com
python tools/cert_expiry.py example.com:443
python tools/inventory_convert.py samples/hosts.csv
```

## Screenshots / how it looks

> Diagrams above show architecture. Run the stack locally and attach UI screenshots here if needed:
> - `docs/screenshots/` folder (optional)
> - keep secrets out of screenshots
