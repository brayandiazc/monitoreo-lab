# Roadmap — Monitoreo-Lab

> Estado y dirección del proyecto. Documento vivo.
> **Última actualización**: 2026-07-02

## Leyenda

- ✅ Hecho
- 🚧 En curso
- 📋 Planificado
- ⏸️ Diferido

## Visión

Ser un laboratorio didáctico, sencillo de levantar y de extender, para aprender
monitoreo y observabilidad modernos (métricas, dashboards y alertas) con el stack
Prometheus + Grafana sobre Docker.

## Estado actual

Stack funcional que se levanta con `docker compose up`: Prometheus recolecta
métricas del host (Node Exporter) y de una app demo en Flask, y Grafana permite
visualizarlas. La configuración de dashboards y data source es manual.

## Por versión / fase

### v1.0 — Laboratorio base ✅

- [x] Stack Docker Compose: Prometheus, Grafana, Node Exporter, app demo.
- [x] Métricas personalizadas en la app demo.
- [x] Documentación completa (arquitectura, convenciones, decisiones).

### v1.1 — Aprovisionamiento automático 📋

- [ ] Data source de Prometheus preaprovisionado en Grafana.
- [ ] Dashboard de la app demo versionado y cargado automáticamente.
- [ ] Volúmenes persistentes para datos de Prometheus y Grafana.

### v1.2 — Alertas y más señales 📋

- [ ] Reglas de alerta en Prometheus (Alertmanager).
- [ ] Ejemplo de alerta por alta latencia o picos de requests.
- [ ] Endpoint `/health` y métricas adicionales en la app demo.

## Backlog / ideas sin agendar

- Añadir logs centralizados (Loki) al stack.
- Fijar versiones de imágenes en lugar de `latest`.
- Ejemplos de instrumentación en otros lenguajes.

## Fuera de alcance

- Despliegue en producción / alta disponibilidad (es un laboratorio local).
- Endurecimiento de seguridad para exposición pública.

## Cómo se actualiza este documento

- Revisar al cerrar cada versión/fase.
- Las decisiones que cambian el rumbo se registran como ADRs en [`../decisions/`](../decisions/README.md).
