# observability-suite

[![ci](https://github.com/qwertqaze102-prog/observability-suite/actions/workflows/ci.yml/badge.svg)](https://github.com/qwertqaze102-prog/observability-suite/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-10b981?style=flat-square)](./LICENSE)
![Prometheus + Grafana](https://img.shields.io/badge/Stack-Prometheus%20%7C%20Grafana%20%7C%20Loki-f59e0b?style=flat-square)

Turnkey observability stack for services and infrastructure: metrics, logs (Loki TSDB v13 with compactor & 30-day retention), blackbox SLA/TLS probing, Alertmanager Telegram/webhook template, dashboards-as-code, and an operational runbook.

![observability-suite stack](assets/stack.svg)

## Telemetry Pipeline

```mermaid
flowchart LR
    APP["App Exporter (:9105)<br/>/healthz · /metrics"] --> PROM["Prometheus (:9090)"]
    BB["Blackbox Exporter (:9115)"] --> PROM
    PROM --> AM["Alertmanager (:9093)"]
    AM -->|webhook| APP
    PT["Promtail"] --> LOKI["Loki (:3100)"]
    PROM --> GRAF["Grafana (:3000)"]
    LOKI --> GRAF
```

## Start

```bash
docker compose up -d --build
```

| Component | URL | Notes |
| :--- | :--- | :--- |
| **Grafana** | http://localhost:3000 | Provisioned datasources & overview dashboard (`admin`/`admin`) |
| **Prometheus** | http://localhost:9090 | Scrape configs + `TargetDown` / `HighErrorRate` rules |
| **Alertmanager** | http://localhost:9093 | Grouping & webhook receiver integration |
| **Loki** | http://localhost:3100 | Log aggregation backend fed by Promtail |
| **Blackbox Exporter** | http://localhost:9115 | HTTP `2xx` endpoint probes |
| **App Exporter** | http://localhost:9105 | Custom Python exporter + `/alert-webhook` |

## Runbooks & Validation

- Incident runbook: [docs/runbooks/target-down.md](./docs/runbooks/target-down.md)
- CI validates `docker compose config`, `promtool check config/rules`, `amtool check-config`, Grafana dashboard JSON, and exporter Python syntax.

## Related

Part of the **[devops-portfolio-hub](https://github.com/qwertqaze102-prog/devops-portfolio-hub)** engineering suite.

## License

[MIT](./LICENSE)
