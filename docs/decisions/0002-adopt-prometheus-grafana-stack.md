# 0002. Adoptar Prometheus + Grafana para el monitoreo

- **Estado**: Aceptada
- **Fecha**: 2026-07-02
- **Decisores**: Brayan Diaz C

## Contexto y problema

El objetivo del laboratorio es enseñar monitoreo y observabilidad modernos de forma
práctica. Necesitamos un stack que sea open source, ampliamente adoptado en la
industria, fácil de levantar en local y con abundante documentación y ejemplos,
para que quien aprenda pueda transferir lo aprendido a entornos reales.

## Opciones consideradas

- **Prometheus + Grafana** — recolección por scraping + visualización; estándar de facto en el ecosistema cloud-native.
- **TICK Stack (Telegraf, InfluxDB, Chronograf, Kapacitor)** — orientado a series temporales, buen rendimiento, pero menos ubicuo en entornos Kubernetes/DevOps.
- **Stack comercial / SaaS (Datadog, New Relic…)** — potentes pero de pago y con menor valor didáctico sobre los fundamentos.

## Decisión

Elegimos **Prometheus + Grafana** porque es el stack de observabilidad más común
en entornos DevOps y cloud-native, es 100% open source, se integra de forma
natural con exporters (Node Exporter) y con librerías de instrumentación
(`prometheus_client`), y tiene una comunidad enorme con dashboards reutilizables.

## Consecuencias

**Positivas:**

- Lo aprendido es directamente transferible a entornos productivos reales.
- Ecosistema rico: exporters, dashboards prehechos, PromQL.
- Todo el stack corre en contenedores, reproducible con Docker Compose.

**Negativas / costos:**

- El modelo de scraping (pull) requiere que cada target exponga `/metrics`.
- Configuración inicial manual de data source y dashboards en Grafana (mitigable con aprovisionamiento, ver roadmap).

**Neutras / a vigilar:**

- Uso de imágenes `latest`: cómodo para el laboratorio, a fijar para reproducibilidad.

## Referencias

- [Prometheus](https://prometheus.io/docs/)
- [Grafana](https://grafana.com/docs/)
- [Node Exporter](https://github.com/prometheus/node_exporter)
- [`../architecture/architecture.md`](../architecture/architecture.md)
