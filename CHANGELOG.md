# Changelog

Todos los cambios notables de este proyecto se documentan en este archivo.

El formato se basa en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/)
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [Unreleased]

### Added

### Changed

- Actualiza la imagen base de la app demo de `python:3.11-slim` a `python:3.14-slim` (#2).
- Actualiza `actions/checkout` de v4 a v7 en el workflow de CI (#1).

### Deprecated

### Removed

### Fixed

### Security

## [1.0.0] - 2026-07-02

### Added

- Stack de monitoreo con Docker Compose: Prometheus, Grafana, Node Exporter y
  una app demo en Python/Flask que expone métricas personalizadas.
- Métricas de aplicación `app_requests_total` y `app_request_latency_seconds`.
- Configuración de scrape de Prometheus para `node_exporter` y `app-demo`.
- Documentación completa del proyecto siguiendo la estructura de la plantilla
  `project-starter-template-es`:
  - Archivos de gobernanza: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`,
    `SECURITY.md`, `LICENSE`, `.editorconfig`, `.env.example`.
  - `docs/` con arquitectura, stack, roadmap, glosario, decisiones (ADRs) y
    convenciones (observabilidad, despliegue, calidad, secretos, testing).
  - Plantillas de GitHub: issues, pull requests, labeler, dependabot y CI.
- Credenciales de Grafana configurables por variables de entorno
  (`GRAFANA_ADMIN_USER` / `GRAFANA_ADMIN_PASSWORD`).

<!--
Enlaces de comparación entre versiones:
[Unreleased]: https://github.com/brayandiazc/monitoreo-lab/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/brayandiazc/monitoreo-lab/releases/tag/v1.0.0
-->

[Unreleased]: https://github.com/brayandiazc/monitoreo-lab/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/brayandiazc/monitoreo-lab/releases/tag/v1.0.0
