# Stack Tecnológico

> Fuente de verdad de las tecnologías y versiones del proyecto.
> **Última actualización**: 2026-07-02

## Aplicación demo

| Categoría          | Tecnología          | Versión      | Por qué                                              |
| ------------------ | ------------------- | ------------ | ---------------------------------------------------- |
| Runtime            | Python              | 3.11 (slim)  | Ligero y suficiente para una app demo.               |
| Framework web      | Flask               | última       | Mínimo para exponer endpoints HTTP.                  |
| Cliente de métricas| `prometheus_client` | última       | Instrumentación oficial de Prometheus para Python.   |

## Observabilidad

| Categoría          | Tecnología                 | Versión (imagen)        | Por qué                                            |
| ------------------ | -------------------------- | ----------------------- | -------------------------------------------------- |
| Recolección        | Prometheus                 | `prom/prometheus:latest`| Estándar de facto para métricas por scraping.      |
| Visualización      | Grafana                    | `grafana/grafana:latest`| Dashboards y alertas sobre Prometheus.             |
| Métricas del host  | Node Exporter              | `prom/node-exporter:latest` | Métricas de CPU, memoria, disco y red del host. |

## DevOps & Herramientas

| Categoría    | Tecnología               |
| ------------ | ------------------------ |
| Contenedores | Docker                   |
| Orquestación | Docker Compose           |
| CI/CD        | GitHub Actions (ejemplo) |
| Monitoreo    | Prometheus + Grafana     |

## Puertos expuestos

| Servicio      | Puerto host | Puerto contenedor |
| ------------- | ----------- | ----------------- |
| App Demo      | `5001`      | `5000`            |
| Prometheus    | `9090`      | `9090`            |
| Grafana       | `3000`      | `3000`            |
| Node Exporter | `9100`      | `9100`            |

## Versiones mínimas soportadas

- Docker >= 20.10
- Docker Compose >= 2.0

> **Nota sobre `latest`**: para un laboratorio es cómodo usar `latest`. Para
> despliegues reproducibles, fija versiones concretas de las imágenes.
