# Política de Seguridad

Este documento describe cómo reportar vulnerabilidades en **Monitoreo-Lab** y qué prácticas de seguridad seguimos en el repositorio.

> **Nota**: Monitoreo-Lab es un laboratorio educativo pensado para ejecutarse en
> local. Sus servicios (Grafana, Prometheus, Node Exporter, app demo) **no están
> endurecidos para producción** y no deberían exponerse a Internet tal cual.

## Tabla de Contenidos

- [Reporte de Vulnerabilidades](#reporte-de-vulnerabilidades)
  - [Información a incluir](#información-a-incluir)
  - [Qué esperar](#qué-esperar)
- [Versiones Soportadas](#versiones-soportadas)
- [Alcance](#alcance)
- [Fuera de Alcance](#fuera-de-alcance)
- [Manejo de Secretos](#manejo-de-secretos)
- [Dependencias](#dependencias)
- [Prácticas de Desarrollo Seguro](#prácticas-de-desarrollo-seguro)
- [Respuesta a Incidentes](#respuesta-a-incidentes)
- [Reconocimientos](#reconocimientos)
- [Contacto](#contacto)

## Reporte de Vulnerabilidades

Si descubres una vulnerabilidad de seguridad, **no abras un issue público**. Repórtala de forma privada a través de uno de estos canales:

- **Email**: <brayandiazc@gmail.com> (preferido — usa un asunto que empiece con `Security:` para priorizarlo).
- **GitHub Security Advisories**: pestaña _Security_ del repositorio → _Report a vulnerability_.

### Información a incluir

Para poder triagear y responder rápido, incluye:

1. Descripción clara de la vulnerabilidad.
2. Pasos para reproducirla (PoC si es posible).
3. Impacto estimado (qué se puede comprometer).
4. Versión / commit afectado.
5. Sugerencia de mitigación (opcional).
6. Si quieres crédito público en la corrección, indica nombre y handle.

### Qué esperar

| Etapa                              | Tiempo objetivo             |
| ---------------------------------- | --------------------------- |
| Acuse de recibo                    | 48 horas hábiles            |
| Triage inicial y severidad         | 5 días hábiles              |
| Corrección de severidad crítica    | 7 días                      |
| Corrección de severidad alta       | 30 días                     |
| Corrección de severidad media/baja | próxima release planificada |

Nos comprometemos a confirmar la recepción, mantenerte informado del progreso, no tomar represalias legales contra reportes de buena fe y acreditarte en el changelog/advisory una vez publicada la corrección (si lo deseas).

## Versiones Soportadas

| Versión                 | Soporte de seguridad     |
| ----------------------- | ------------------------ |
| `main` (rama principal) | Sí                       |
| Releases / tags         | Última versión publicada |

## Alcance

Superficies **en alcance** para reportes de seguridad:

- Código fuente del repositorio (app demo, `Dockerfile`, `docker-compose.yml`).
- Configuración de Prometheus y de los contenedores del stack.
- Pipelines de CI/CD del repositorio (`.github/workflows/`).

Ejemplos de hallazgos de interés:

- Inyecciones (comandos, plantillas, deserialización).
- Exposición de datos sensibles (claves de API, secretos, credenciales).
- Configuraciones inseguras del stack (credenciales por defecto expuestas, puertos abiertos innecesarios).
- Vulnerabilidades en dependencias o imágenes base con impacto demostrable.
- Server-Side Request Forgery (SSRF) a través de la configuración de scrape.

## Fuera de Alcance

Los siguientes hallazgos **no califican** como vulnerabilidades:

- Reportes de scanners automáticos sin impacto demostrado.
- El uso de credenciales por defecto `admin/admin` en Grafana en un despliegue
  local de laboratorio (es un valor de ejemplo documentado; cámbialo vía `.env`).
- Ausencia de TLS/HTTPS en el entorno local.
- Self-XSS, ingeniería social, phishing.
- Denegación de servicio (DoS / DDoS) por volumen de tráfico.
- Divulgación de información ya pública.

## Manejo de Secretos

- **Nunca** commitear secretos en texto plano (claves de API, tokens, contraseñas, certificados privados, archivos `.env` con valores reales).
- Las credenciales de Grafana se configuran vía variables de entorno (`.env`), nunca hardcodeadas en el repo. Ver [`docs/conventions/secrets.md`](docs/conventions/secrets.md).
- Comparte las credenciales fuera de banda con nuevos colaboradores (nunca por git, email en texto plano ni chat público).
- En CI/CD, los secretos viven como **secrets cifrados** del proveedor (p. ej. GitHub Actions Secrets).
- Rota credenciales periódicamente (sugerido cada **90 días**) y de inmediato ante sospecha de compromiso.
- Si un secreto se commitea por error: **rota el secreto antes de limpiar la historia**. Reescribir la historia no es suficiente — asume que ya está comprometido.

## Dependencias

- Las dependencias de Python viven en `app-demo/requirements.txt`.
- Las imágenes base de los contenedores (`prom/prometheus`, `grafana/grafana`, `prom/node-exporter`, `python`) se actualizan periódicamente.
- Las actualizaciones automáticas se gestionan con **Dependabot** (`.github/dependabot.yml`) — PRs revisados por humanos antes del merge.
- Las vulnerabilidades críticas en dependencias se atienden con la misma prioridad que las del propio código.

## Prácticas de Desarrollo Seguro

### Configuración del stack

- No expongas los puertos del stack (`3000`, `9090`, `9100`, `5001`) a redes no confiables.
- Cambia la contraseña por defecto de Grafana antes de cualquier despliegue no local.
- Fija versiones de imágenes en lugar de `latest` para despliegues reproducibles.

### Validación de Input

- Valida y normaliza el input en todos los bordes de la app demo.
- Codifica el output según el contexto.

### Logging y Monitoreo

- No loguees secretos, contraseñas, tokens ni PII innecesaria.
- El propio stack (Prometheus + Grafana) sirve para monitorear anomalías y picos de error.

### Code Review

- Toda PR requiere aprobación antes del merge (ver [CONTRIBUTING.md](CONTRIBUTING.md)).
- Los cambios sensibles (manejo de secretos, configuración de red o de contenedores) requieren revisión específica de seguridad.

## Respuesta a Incidentes

En caso de incidente de seguridad confirmado:

1. **Contener**: aislar el sistema afectado, revocar credenciales comprometidas.
2. **Comunicar internamente**: notificar al equipo responsable por el canal definido.
3. **Investigar**: identificar causa raíz, alcance y vectores de explotación.
4. **Remediar**: aplicar la corrección, redeploy, rotar todos los secretos potencialmente expuestos.
5. **Notificar a los afectados**: según las obligaciones legales aplicables.
6. **Post-mortem**: documentar el incidente, lecciones aprendidas y acciones correctivas.

## Reconocimientos

Agradecemos a quienes reportan vulnerabilidades de forma responsable.

<!-- Orden cronológico inverso. Formato: - YYYY-MM-DD — Nombre/Handle — Resumen breve -->

- _Aún no hay reportes públicos._

## Contacto

- **Reportes de seguridad**: <brayandiazc@gmail.com> (asunto: `Security: …`)
- **Consultas generales**: <brayandiazc@gmail.com>

---

> Versión: 1.0 — Última actualización: 2026-07-02
