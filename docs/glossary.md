# Glosario

Vocabulario compartido del dominio de observabilidad y del proyecto. Mantén las
definiciones cortas y sin ambigüedad para que todo el equipo use los términos de
la misma forma.

| Término            | Definición                                                                                          |
| ------------------ | --------------------------------------------------------------------------------------------------- |
| Counter            | Tipo de métrica de Prometheus que solo aumenta (p. ej. `app_requests_total`).                       |
| Dashboard          | Conjunto de paneles en Grafana que visualiza métricas relacionadas.                                 |
| Exporter           | Servicio que expone métricas de un sistema en formato Prometheus (p. ej. Node Exporter).            |
| Grafana            | Plataforma de visualización y alertas conectada a fuentes de datos como Prometheus.                 |
| Histogram          | Tipo de métrica que agrupa observaciones en buckets (p. ej. `app_request_latency_seconds`).         |
| Métrica            | Valor numérico medido a lo largo del tiempo (requests, latencia, uso de CPU…).                       |
| Node Exporter      | Exporter que publica métricas del host: CPU, memoria, disco, red.                                    |
| Observabilidad     | Capacidad de entender el estado interno de un sistema a partir de sus señales (métricas, logs…).    |
| PromQL             | Lenguaje de consulta de Prometheus para explorar y agregar métricas.                                 |
| Prometheus         | Sistema de recolección y almacenamiento de métricas basado en scraping.                             |
| Scrape             | Acción periódica de Prometheus de leer el endpoint `/metrics` de un target.                         |
| Target             | Endpoint que Prometheus monitorea (p. ej. `app-demo:5000`, `node_exporter:9100`).                   |

> Convención: ordena los términos alfabéticamente y enlaza al documento donde se
> detalla cada concepto cuando aplique.
