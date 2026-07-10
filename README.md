# observability-suite

Full observability stack for services and infrastructure.

Includes Prometheus, Alertmanager, Grafana, Loki, Promtail, Blackbox exporter and an application metrics exporter.

## Start

```bash
docker compose up -d --build
```

| Component | URL |
|-----------|-----|
| Grafana | http://localhost:3000 (admin/admin) |
| Prometheus | http://localhost:9090 |
| Alertmanager | http://localhost:9093 |
| Loki | http://localhost:3100 |

## Included
- scrape configs and alert rules
- Alertmanager webhook receiver
- Grafana dashboards as code
- endpoint probing via blackbox
- runbook for TargetDown

## License
MIT
