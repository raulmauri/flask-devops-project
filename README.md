
# ARQUITECTURA

┌──────────────────────────┐
│      GitHub Actions       │
│  - build Docker image     │
│  - Trivy scan             │
│  - versionado (SHA)       │
│  - deploy por SSH         │
└───────────┬──────────────┘
            │
            ▼
┌──────────────────────────────────────────────┐
│           HOST LOCAL (Docker Compose)         │
│                                              │
│  [NGINX]  →  [Flask x2]                       │
│                ├─ logs → Filebeat → ELK       │
│                ├─ metrics → Prometheus        │
│                └─ healthchecks                │
│                                              │
│  Prometheus + Grafana (alertas)               │
│  Elasticsearch + Kibana (logs)                │
│  Vault (secrets)                              │
└──────────────────────────────────────────────┘


# ESTRUCTURA COMPLETA DEL REPOSITORIO

flask-devops-project/
├── app/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── infra/
│   ├── docker-compose.yml
│   ├── nginx/nginx.conf
│   ├── prometheus/prometheus.yml
│   ├── elk/filebeat.yml
│
├── .github/workflows/
│   └── ci-cd.yml
│
├── docs/
│   ├── architecture.md
│   ├── deploy.md
│   └── evidences.md
│
└── README.md



# Plataforma Local DevOps – Flask

Este proyecto implementa una plataforma local de CI/CD, observabilidad y seguridad
utilizando Flask, Docker, Docker Compose y GitHub Actions.

## CI/CD
GitHub Actions se utiliza exclusivamente como orquestador del pipeline.
La aplicación y todos los servicios se ejecutan íntegramente en infraestructura local.

## Observabilidad
- Logs: ELK
- Métricas: Prometheus + Grafana
- Alertas: Prometheus

## Seguridad
- Escaneo automático con Trivy
- Gestión de secretos sin credenciales en el repositorio
- Hardening básico de contenedores

## Ejecución
```bash
docker-compose up -d