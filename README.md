## Detalle Técnico (arquitectura)

```plaintext
      GitHub Actions
   | - Build Docker image
   | - Trivy scan
   | - Versionado (SHA)
   | - Deploy por SSH
   └───────────┬──────────────┘
               │
               ▼
   ┌──────────────────────────────────────────────┐
   │           HOST LOCAL (Docker Compose)        │
   │                                              │
   │  [NGINX]  →  [Flask x2]                      │
   │               ├─ logs → Filebeat → ELK       │
   │               ├─ metrics → Prometheus        │
   │               └─ healthchecks                │
   │                                              │
   │  Prometheus + Grafana (alertas)              │
   │  Elasticsearch + Kibana (logs)               │
   │  Vault (secrets)                             │
   └──────────────────────────────────────────────┘
```

## 📂 Estructura del Repositorio

El proyecto sigue una estructura modular separando el código fuente de la infraestructura:

```bash
flask-devops-project/
├── app/
│   ├── app.py                  # Código Fuente de la Aplicación
│   ├── requirements.txt        # Lógica principal (Flask)
│   └── Dockerfile              # Dependencias de Python
│
├── infra/                      # Definición del contenedor App
│   ├── docker-compose.yml      # Infraestructura como Código (IaC)
│   ├── nginx/nginx.conf                  # Orquestación de servicios
│   ├── prometheus/alert.rules.yml
│   ├── prometheus/prometheus.yml
│   ├── elk/filebeat.yml
│   └── elk/Dockerfile
│
├── .github/workflows/
│   └── ci-cd.yml
│
├── docs/
│   └── evidences.md
│
└── README.md
```

# Plataforma Local DevOps – Flask

Este proyecto implementa una plataforma local de CI/CD, observabilidad y seguridad
utilizando Flask, Docker, Docker Compose y GitHub Actions.

## Pipeline CI/CD
GitHub Actions se utiliza exclusivamente como orquestador del pipeline.

La aplicación y todos los servicios se ejecutan íntegramente en infraestructura local.
El pipeline definido en GitHub Actions (.github/workflows/ci-cd.yml) realiza:

- Build: Construcción de la imagen.
- Security Scan: Análisis con Trivy.
- Deploy: Despliegue automático en el host local.

## Observabilidad
- Logs: ELK stack
    * Logs Centralizados: Se utiliza Filebeat como agente para recolectar los logs de los contenedores y enviarlos a Elasticsearch.
    * Visualización: Kibana permite filtrar logs por contenedor, nivel de severidad y trazas.
- Métricas: Prometheus + Grafana
    * Scraping: Prometheus recolecta métricas cada 15 segundos desde /metrics.
    * Implementacion de node-exporter
    * Dashboards: Grafana visualiza CPU, Memoria, Latencia de peticiones y Tasa de errores HTTP.
- Alertas: Prometheus
    * Alertas: Se han configurado alertas automáticas en caso de caída del servicio (up == 0).

## Seguridad
- Escaneo automático con Trivy
    * Escanea contenedor y dependencias.
    * Bloquea despliegues por vulnerabilidades críticas o altas.
    * Genera reportes descargables

- Gestión de secretos sin credenciales en el repositorio
- Hardening básico de contenedores
    * Docker daemon configurado para ejecutar contenedores con privilegios mínimos.
    * Uso de imagenes minimas (Imagen slim)
    * Separación de redes Docker (Aislamiento lógico)
    * Uso de --no-cache-dir (Reduce residuos y CVEs)
    * No uso de usuario root en contenedores (Evita escalada de privilegios)

## Operaciones y Resiliencia
- Alta Disponibilidad: Nginx balancea la carga entre 2 réplicas de la aplicación.
- Self-Healing: Docker Compose vigila los contenedores. Si la aplicación falla (simulable), Docker la reinicia automáticamente.


## Ejecución de proyecto
```bash
cd infra/
docker-compose up -d --build
```

## Ejecucion de pipeline
El Pipeline CI/CD (action) se ejecuta en Github