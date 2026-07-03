# Convenciones de observabilidad

> Cómo instrumentamos, recolectamos y visualizamos métricas en Monitoreo-Lab.
> **Última actualización**: 2026-07-02

## Stack

- **Instrumentación**: `prometheus_client` (Python) en la app demo.
- **Recolección**: Prometheus (scraping de endpoints `/metrics`).
- **Visualización y alertas**: Grafana.
- **Métricas del host**: Node Exporter.

## Estructura

- `app-demo/app.py` — define las métricas de aplicación y el endpoint `/metrics`.
- `prometheus/prometheus.yml` — define los targets y el intervalo de scrape.

## Reglas

- Toda métrica expuesta usa `snake_case` y, cuando aplique, un **sufijo de unidad**:
  `_total` para counters, `_seconds` para duraciones, `_bytes` para tamaños.
- Cada nueva funcionalidad instrumentada debe exponerse en el endpoint `/metrics`.
- Todo nuevo target debe registrarse en `prometheus/prometheus.yml` y quedar **UP**
  en _Status → Targets_ antes de considerarse listo.
- Usa **labels** con moderación (p. ej. `endpoint`) y evita labels de alta
  cardinalidad (IDs de usuario, timestamps).
- No expongas datos sensibles como valores o labels de métricas.

## Tipos de métrica

| Tipo      | Uso                                    | Ejemplo en la app demo             |
| --------- | -------------------------------------- | ---------------------------------- |
| Counter   | Valores que solo aumentan              | `app_requests_total`               |
| Histogram | Distribución de observaciones          | `app_request_latency_seconds`      |
| Gauge     | Valores que suben y bajan              | (candidato: conexiones activas)    |

## Ejemplos

Instrumentación de una métrica en Python:

```python
from prometheus_client import Counter, Histogram

REQUEST_COUNT = Counter('app_requests_total', 'Total de peticiones', ['endpoint'])
REQUEST_LATENCY = Histogram('app_request_latency_seconds', 'Latencia', ['endpoint'])

REQUEST_COUNT.labels(endpoint='/').inc()
with REQUEST_LATENCY.labels(endpoint='/').time():
    ...  # lógica del endpoint
```

Consultas PromQL frecuentes:

```promql
sum(rate(app_requests_total[1m]))                    # requests por minuto
avg_over_time(app_request_latency_seconds_sum[5m])   # latencia promedio (5 min)
```

## Comandos útiles

```bash
# Ver las métricas crudas de la app
curl http://localhost:5001/metrics

# Ver los targets desde la API de Prometheus
curl http://localhost:9090/api/v1/targets
```

## Referencias

- [Prometheus — naming conventions](https://prometheus.io/docs/practices/naming/)
- [prometheus_client (Python)](https://github.com/prometheus/client_python)
- [`../architecture/architecture.md`](../architecture/architecture.md)
