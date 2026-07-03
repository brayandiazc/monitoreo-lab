# Monitoreo-Lab — Arquitectura

> Vista de alto nivel de cómo está construido el sistema y cómo se reparten las
> responsabilidades. Para el stack real (versiones, imágenes) ver
> [`stack.md`](stack.md).
>
> **Última actualización**: 2026-07-02

## Diagrama

```mermaid
graph TD
    subgraph Host
        NE[Node Exporter\n:9100]
    end
    subgraph "Aplicación demo"
        APP[App Demo Flask\n:5000 -> :5001]
    end
    subgraph "Recolección"
        P[(Prometheus\n:9090)]
    end
    subgraph "Visualización"
        G[Grafana\n:3000]
    end

    NE -->|/metrics| P
    APP -->|/metrics| P
    P -->|PromQL| G
```

## Componentes

| Componente    | Responsabilidad                                             | Tecnología             |
| ------------- | ---------------------------------------------------------- | ---------------------- |
| App Demo      | Expone endpoints HTTP y publica métricas personalizadas.   | Python 3.11 + Flask    |
| Node Exporter | Publica métricas del host (CPU, memoria, disco, red).      | Prometheus Node Exporter |
| Prometheus    | Recolecta (scrape) y almacena métricas de los targets.     | Prometheus             |
| Grafana       | Visualiza métricas y permite crear dashboards y alertas.   | Grafana                |

## Decisiones clave

| Decisión                                       | Razón                                                            |
| ---------------------------------------------- | ---------------------------------------------------------------- |
| Prometheus + Grafana como stack de monitoreo   | Estándar de facto, open source y ampliamente documentado. Ver [ADR-0002](../decisions/0002-adopt-prometheus-grafana-stack.md). |
| Orquestación con Docker Compose                | Levantar todo el laboratorio con un solo comando, reproducible.  |
| App demo en Flask                              | Mínima y clara para enseñar cómo instrumentar métricas propias.  |

> El detalle y las alternativas de cada decisión relevante se registran como
> ADRs en [`../decisions/`](../decisions/README.md).

## Reglas no negociables

- Cada target monitoreado expone sus métricas en un endpoint `/metrics` en formato Prometheus.
- La configuración de scrape vive en `prometheus/prometheus.yml` (fuente de verdad de qué se monitorea).
- Los servicios se comunican por la red interna de Docker Compose usando sus nombres de servicio.

## Flujo principal

```mermaid
sequenceDiagram
    actor U as Usuario
    participant APP as App Demo
    participant P as Prometheus
    participant G as Grafana
    U->>APP: GET /
    APP-->>U: Respuesta + incrementa métricas
    P->>APP: scrape /metrics (cada 5s)
    P->>P: almacena series temporales
    U->>G: Abre dashboard
    G->>P: consulta PromQL
    P-->>G: series de datos
    G-->>U: gráficos
```

## Referencias

- [`stack.md`](stack.md) — stack tecnológico y versiones.
- [`../conventions/observability.md`](../conventions/observability.md) — cómo instrumentamos y monitoreamos.
- [`../conventions/deploy.md`](../conventions/deploy.md) — operación del stack.
